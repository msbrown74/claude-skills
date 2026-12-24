# Text Humanization Skill: credits and license notices

Author: msbrown74

This skill draws on the published works listed below. Credit, source links and license notices for each follow.

## License of this skill

Except for the passages named in the Wikipedia section below, this skill is released under the MIT License. The license text is in the LICENSE file in this folder. The notices for the third-party works that follow are kept as published by their authors.

## Wikipedia: Signs of AI writing

- Page: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Authors: the page's contributors, listed in its history at https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&action=history
- Maintained by WikiProject AI Cleanup: https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup
- License: Wikipedia text is available under the Creative Commons Attribution-ShareAlike 4.0 International license (CC BY-SA 4.0): https://creativecommons.org/licenses/by-sa/4.0/
- Accessed: 2026-12-24

The page is a field guide to patterns that appear in AI-written text. It informed this skill's pattern catalog, including its vocabulary, formatting, citation and chatbot-residue patterns. This skill was written by msbrown74. It is not endorsed by Wikipedia, WikiProject AI Cleanup or the Wikimedia Foundation.

### CC BY-SA 4.0 notice for the shared phrase lists

A word-for-word comparison of this skill against the page, run on 2026-11-12, found no shared headings and no shared prose sentences. It found six ordered lists of short phrases that appear in the same order on both. They cover about 4% of this skill's words and sit in these places in SKILL.md:

- Channel 1 (ZERO-DRIFT BOUNDARY): a list of vague attributions.
- Channel 10 (VOCABULARY PROFILE FLATTENING): three lists, covering importance-inflating wording, stock phrases such as "key turning point", and promotional wording.
- Channel 13 (RESIDUAL-ARTIFACT SWEEP): two lists, covering chatbot phrases and knowledge-cutoff or source-availability disclaimers.

A second comparison, run on 2026-12-24, found the same six lists and one more close match: the channel 13 sentence on corrective framings (sources or claims to be treated as speculative, information that does not establish something, and topics that should not be confused), which follows the page's wording.

To the extent copyright protects those lists and that sentence, they are adapted from the Wikipedia page and are available under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/), with credit to the page's contributors through the links above. Each list sits inside this skill's own instructions, and the terms around it differ from the page. Anyone who reuses those lists or that sentence may do so under CC BY-SA 4.0. Everything else in the skill stays under the MIT License.

## blader/humanizer

- Repository: https://github.com/blader/humanizer
- Author: Siqi Chen
- License: MIT (notice below)
- Versions reviewed: 2.9.0 through 5.0.2, accessed 2026-12-24

This published humanizer skill is itself built on the Wikipedia page above. Several of its pattern families and its chat, file and embedded output modes parallel those in this skill. This skill was written by msbrown74 and is not endorsed by its author.

### MIT license notice for blader/humanizer

MIT License

Copyright (c) 2025 Siqi Chen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Aboudjem/humanizer-skill

- Repository: https://github.com/Aboudjem/humanizer-skill
- Author: Adam Boudjemaa
- License: MIT (notice below)
- Version reviewed: repository commit 0a5f1c8 (2026-12-16), release v0.8.5, accessed 2026-12-24

This published humanizer skill lists AI-tool markup leaks across five chatbot providers, along with the tracking parameters those tools add to URLs. It also applies a tiered vocabulary rule that treats lower-tier words as evidence only in clusters, and it protects quoted, technical and human-written text. Each of these parallels this skill. This skill was written by msbrown74 and is not endorsed by its author.

### MIT license notice for Aboudjem/humanizer-skill

MIT License

Copyright (c) 2026 Adam Boudjemaa

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
