"""cover_lib.py (v1.1.1) - Python helpers for original Spotify playlist covers.
Author: msbrown74. Needs numpy and opencv-python (cv2). All functions work on float32 linear RGB arrays (0..1+)
of shape (H, W, 3); finish() converts to an 8-bit sRGB image (RGB order; flip the last axis before cv2.imwrite).
Parts: nebula/starfield (equirect for a Blender world, planar for a flat backdrop), sky_sea (sunset or dawn cloud sea),
sparkle (stars), finish (bloom, vignette, grain, gamma), over (alpha composite), plus lin, grad, glow_bg, bokeh, load_rgba.
Blender PNGs are straight-alpha sRGB: apply lin() to the RGB before over(). cairo surfaces are premultiplied: use bg*(1-a)+rgb.
Run directly, it writes env_violet/teal .hdr and preview JPEGs to the current directory.
"""
try:
    import numpy as np, cv2
except ImportError as e:
    raise SystemExit("Missing package '%s'. Install with: pip install numpy opencv-python" % e.name)
def _field(dirs,seed,n=36,fmin=1.2,fmax=9.0):
    r=np.random.default_rng(seed); acc=np.zeros(dirs.shape[:2],np.float32)
    for i in range(n):
        k=r.normal(size=3); k/=np.linalg.norm(k); f=r.uniform(fmin,fmax)**1.0
        acc+=np.sin(2*np.pi*f*(dirs@k).astype(np.float32)+r.uniform(0,6.28))*(1.0/np.sqrt(f))
    acc/=acc.std()*3
    return acc
def nebula(dirs,palette,band_axis=(0.3,1.0,0.2),band_w=0.45,seed=1,gain=1.0):
    d=dirs.astype(np.float32)
    w=_field(d,seed,24,0.6,2.5)
    d2=d+0.10*np.stack([_field(d,seed+10+i,12,0.6,2.0) for i in range(3)],-1)
    a=_field(d2,seed+3,40,0.8,4.5)
    b=_field(d2,seed+4,40,2.0,9.0)
    ax=np.array(band_axis,np.float32); ax/=np.linalg.norm(ax)
    lat=(d@ax); band=np.exp(-(lat/band_w)**2)
    dens=np.clip(0.35+0.9*a+0.25*b,0,1.6)*(0.12+band*1.3)
    dens=np.clip(dens,0,None)**2.2
    t=np.clip(0.5+0.6*w+0.4*a,0,1)
    cols=np.array(palette,np.float32)   # 4 colors ramp
    idx=t*(len(cols)-1); i0=np.clip(idx.astype(int),0,len(cols)-2); fr=(idx-i0)[...,None]
    col=cols[i0]*(1-fr)+cols[i0+1]*fr
    return col*dens[...,None]*gain
def stars(h,w,count,seed=7,maxb=40,size=1):
    r=np.random.default_rng(seed); img=np.zeros((h,w,3),np.float32)
    ys=r.integers(0,h,count); xs=r.integers(0,w,count); b=np.exp(r.normal(0,1.1,count))*0.6
    tint=r.choice(3,count,p=[0.6,0.25,0.15])
    cols=np.array([[1,1,1],[1.0,0.8,0.55],[0.6,0.75,1.0]],np.float32)[tint]
    img[ys,xs]=np.minimum(b,maxb)[:,None]*cols
    img=cv2.GaussianBlur(img,(0,0),size)*(4*size**2)
    return img
def equirect(W,H,palette,seed=1,gain=1.0,nstars=3500,axis=(0.3,1.0,0.2)):
    lon=(np.arange(W)+0.5)/W*2*np.pi-np.pi; lat=np.pi/2-(np.arange(H)+0.5)/H*np.pi
    LON,LAT=np.meshgrid(lon,lat)
    dirs=np.stack([np.cos(LAT)*np.cos(LON),np.cos(LAT)*np.sin(LON),np.sin(LAT)],-1)
    neb=nebula(dirs,palette,band_axis=axis,seed=seed,gain=gain)
    st=stars(H,W,nstars,seed+5,size=1.0)
    return neb+st
def planar(res,palette,seed=1,gain=1.0,nstars=1800,axis=(0.3,1.0,0.2),fov=1.1,yaw=0.0,pitch=0.0):
    ys,xs=np.mgrid[0:res,0:res].astype(np.float32)
    x=(xs/res-0.5)*fov; y=-(ys/res-0.5)*fov; z=np.ones_like(x)
    d=np.stack([x,y,z],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True)
    c,s=np.cos(yaw),np.sin(yaw); R=np.array([[c,0,s],[0,1,0],[-s,0,c]],np.float32); d=d@R.T
    neb=nebula(d,palette,band_axis=axis,seed=seed,gain=gain)
    st=stars(res,res,nstars,seed+5,size=res/1000)
    return neb+st
PAL_VIOLET=[(0.01,0.01,0.05),(0.10,0.03,0.30),(0.55,0.08,0.45),(0.95,0.45,0.25)]
PAL_TEAL=[(0.005,0.01,0.04),(0.02,0.10,0.28),(0.05,0.45,0.60),(0.85,0.65,0.35)]
def lin(a): return np.power(a,2.2)
def glow_bg(res,top,bot,center,rad,col,strength=1.0,seed=1):
    y,x=np.mgrid[0:res,0:res].astype(np.float32)/res
    t=y[...,None]
    bg=np.array(top,np.float32)*(1-t)+np.array(bot,np.float32)*t
    d2=((x-center[0])**2+(y-center[1])**2)/(rad**2)
    g=np.exp(-d2)[...,None]*np.array(col,np.float32)*strength
    return bg+g
def bokeh(img,n,col,rmin,rmax,seed=3,alpha=0.35,region=None):
    res=img.shape[0]; rng=np.random.default_rng(seed); layer=np.zeros_like(img)
    for _ in range(n):
        x,y=rng.uniform(0,res,2); r=rng.uniform(rmin,rmax)*res
        if region: x=rng.uniform(region[0],region[1])*res; y=rng.uniform(region[2],region[3])*res
        c=np.array(col)*rng.uniform(0.3,1.0)
        cv2.circle(layer,(int(x),int(y)),int(r),tuple(float(v) for v in c),-1,cv2.LINE_AA)
    layer=cv2.GaussianBlur(layer,(0,0),res*0.002)
    return img+layer*alpha
def finish(img,bloom=0.35,vig=0.35,grain=0.012,seed=5,gamma=True):
    res=img.shape[0]; rng=np.random.default_rng(seed)
    br=np.clip(img-0.8,0,None)
    bl=cv2.GaussianBlur(br,(0,0),res*0.03)+0.5*cv2.GaussianBlur(br,(0,0),res*0.09)
    img=img+bl*bloom
    y,x=np.mgrid[0:res,0:res].astype(np.float32)/res
    v=1-vig*(((x-.5)**2+(y-.5)**2)*2.2)
    img=img*v[...,None]
    img=img+rng.normal(0,grain,img.shape[:2])[...,None]
    img=np.clip(img,0,1)
    return (np.power(img,1/2.2)*255+0.5).astype(np.uint8) if gamma else (img*255).astype(np.uint8)
def over(bg,fg_rgba):
    a=fg_rgba[...,3:4]; return bg*(1-a)+fg_rgba[...,:3]*a
def load_rgba(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im is None: raise FileNotFoundError(p)
    im=im.astype(np.float32)/255.0
    if im.ndim==2: im=np.dstack([im,im,im])
    if im.shape[2]==3: im=np.dstack([im,np.ones(im.shape[:2],np.float32)])
    return np.dstack([im[...,2],im[...,1],im[...,0],im[...,3]])   # BGRA->RGBA

def grad(stops,t):
    t=np.clip(t,0,1); out=np.zeros(t.shape+(3,),np.float32)
    xs=[s[0] for s in stops]
    for c in range(3): out[...,c]=np.interp(t,xs,[s[1][c] for s in stops])
    return out
def sky_sea(R,seed=3,sun=(0.3,0.50),hor=0.52,top=(0.02,0.04,0.20),mid=(0.28,0.16,0.48),low=(1.0,0.42,0.16),sea_lo=(0.22,0.14,0.38),sea_hi=(1.0,0.62,0.38),clouds_sky=0.3):
    y,x=np.mgrid[0:R,0:R].astype(np.float32)/R
    img=np.zeros((R,R,3),np.float32)
    t=np.clip((hor-y)/hor,0,1)
    sk=grad([(0,low),(0.18,mid),(1,top)],t)
    img[:]=sk
    sd=np.sqrt((x-sun[0])**2+((y-sun[1])*1.2)**2)
    img+=np.exp(-(sd/0.09)**2)[...,None]*np.array([3.0,1.8,0.8])+np.exp(-(sd/0.42)**2)[...,None]*np.array([0.45,0.22,0.12])
    # sky wisps
    X=np.stack([x*2.2,y*7.0,np.full_like(x,0.3)],-1)
    f=np.clip(_field(X,seed,30,1.0,2.5)*0.8+0.2,0,1)*np.exp(-((hor-y)/0.28)**2)*clouds_sky
    img=img*(1-f[...,None]*0.5)+f[...,None]*np.array(low)*0.5
    # cloud sea with perspective
    m=y>hor
    d=np.clip(y-hor,0.002,1)
    u=(x-0.5)/(d*1.6+0.05); v=1.0/(d*1.6+0.05)
    X=np.stack([u*0.9,v*1.1,np.full_like(x,0.7)],-1).astype(np.float32)
    n1=_field(X,seed+5,30,1.0,2.4); n2=_field(X*2.3,seed+6,30,1.0,2.4)
    cl=np.clip(0.55+0.7*n1+0.35*n2,0,1)
    lit=np.clip(1-sd*1.3,0,1)[...,None]*np.clip(cl[...,None]*1.2,0,1)
    sea=np.array(sea_lo)*(1-cl[...,None])+np.array(sea_hi)*cl[...,None]*(0.35+0.9*lit)
    haze=np.exp(-d/0.05)[...,None]
    sea=sea*(1-haze)+np.array(low)*0.9*haze
    img=np.where(m[...,None],sea,img)
    return img.astype(np.float32)

def sparkle(shape,n,seed=1,res=960,minb=0.4,rmax=1.5):
    """Small round stars as an additive layer; multiply by a dark-area mask before adding."""
    rng=np.random.default_rng(seed); L=np.zeros(shape,np.float32)
    for _ in range(n):
        x,y=rng.uniform(0,shape[1]),rng.uniform(0,shape[0]); b=rng.uniform(minb,1.0)**3*2.0; r=rng.uniform(0.7,rmax)*res/1000
        cv2.circle(L,(int(x),int(y)),max(1,int(round(r))),tuple(float(c*b) for c in (1.0,0.95,0.85)),-1,cv2.LINE_AA)
    return cv2.GaussianBlur(L,(0,0),res*0.0009)

if __name__=='__main__':
    for name,pal,seed in (('violet',PAL_VIOLET,3),('teal',PAL_TEAL,9)):
        e=equirect(2048,1024,pal,seed=seed,gain=1.3,nstars=0)
        cv2.imwrite(f'env_{name}.hdr',e[...,::-1].astype(np.float32))
        v=np.clip(e,0,1)**(1/2.2); cv2.imwrite(f'env_{name}_prev.jpg',(v[...,::-1]*255).astype(np.uint8))
    print('ok')

