<!-- readme-header:start -->

<p align="center">
  <img src="./assets/readme/logo.svg" width="100" alt="character-3d">
</p>

<h1 align="center">character-3d</h1>

<p align="center">
  <strong>Guide an AI agent to build and refine editable Blender characters from artwork and organize a modeling guide you can search by part.</strong>
</p>

<p align="center">
  <a href="./README.md">中文</a> · <strong>English</strong> · <a href="./README.ja.md">日本語</a> | <a href="./SKILL.md">文档</a> | <a href="./CONTRIBUTING.md">贡献</a> | <a href="https://github.com/CheshireMew/character-3d/issues">反馈</a>
</p>

<p align="center">
  <a href="https://x.com/0xCheshire" title="X"><img src="https://img.shields.io/badge/X-%400xCheshire-000000?logo=x&amp;logoColor=white" alt="X：@0xCheshire"></a>
  <a href="https://t.me/CheshireBTC" title="Telegram"><img src="https://img.shields.io/badge/Telegram-CheshireBTC-26A5E4?logo=telegram&amp;logoColor=white" alt="Telegram：CheshireBTC"></a>
  <a href="https://blog.blacknico.com/" title="Blog"><img src="https://img.shields.io/badge/Blog-blog.blacknico.com-2E7D32?logo=rss&amp;logoColor=white" alt="博客：blog.blacknico.com"></a>
  <a href="https://blacknico.com/" title="Homepage"><img src="https://img.shields.io/badge/Home-blacknico.com-1F6FEB?logo=googlechrome&amp;logoColor=white" alt="个人主页：blacknico.com"></a>
</p>

<p align="center">
  <a href="https://github.com/CheshireMew/character-3d/stargazers"><img src="https://img.shields.io/github/stars/CheshireMew/character-3d?style=flat" alt="GitHub Stars"></a>
  <a href="https://github.com/CheshireMew/character-3d/forks"><img src="https://img.shields.io/github/forks/CheshireMew/character-3d?style=flat" alt="GitHub Forks"></a>
  <a href="https://github.com/CheshireMew/character-3d/blob/main/LICENSE"><img src="https://img.shields.io/github/license/CheshireMew/character-3d?style=flat" alt="Repository License"></a>
</p>

<!-- readme-header:end -->

## Nyxie · From character art to a Blender model

<p align="center"><img src="./assets/readme/nyxie-art.png" width="30%" alt="Nyxie character artwork"><img src="./assets/readme/nyxie-front.png" width="23%" alt="Nyxie in Blender, front view"><img src="./assets/readme/nyxie-side.png" width="23%" alt="Side view"><img src="./assets/readme/nyxie-back.png" width="23%" alt="Back view"></p>

From left to right, the **original illustration** and **front, side and back renders of the same Blender model**. Compare Nyxie’s expression and proportions in the front view, then follow the short skirt, train and bow around the waist in the other two views.

`character-3d` is an Agent Skill. Give a compatible AI agent your artwork to prepare a modeling guide, build an editable Blender character or refine an existing `.blend` project.

## Install and try it

Run this command with Node.js installed, then select your agent.

```sh
npx skills add CheshireMew/character-3d
```

Attach your artwork and try this request.

> Use $character-3d to turn this illustration into an editable Blender character. Preserve the expression, body proportions and outfit colors. Show me the turnaround first and flag any inferred details. Once I approve it, build the model and render it from the front, side and back.

If you have a turnaround, attach it too. Drawing any missing views requires an agent with image generation tools.

## Choose a task

| What you have | What to ask for | What to review |
| --- | --- | --- |
| Artwork, turnarounds or a turntable video | Prepare an AI modeling guide | A PDF, an index searchable by part, figure or page, and editable layout files |
| Artwork and an optional base mesh | Build the character in Blender | An editable project, modeling scripts, and full-color renders from three views |
| An existing project and a specific issue | Revise one part while preserving the baseline | A separate candidate file, a reference overlay and new renders of the affected views |

**Example revision**

> Use $character-3d to refine the train in this project. Keep the front hem length and the bow at the back of the waist. Smooth the line from the waist to the train in profile, save a new version and show full-color side and rear three-quarter renders.

When a construction problem comes up, the agent looks for public tutorials, explains the relevant principle and tests it on one part. The final guide uses selected artwork and verified views of the current model. Pitfalls are described in text.

## Run the tools

Start with the [skill instructions](SKILL.md) to organize existing references. To work on a local model, the agent needs command execution. From the skill root, these commands show detected tools and list the available commands.

```sh
python -X utf8 -B scripts/run.py tools
python -X utf8 -B scripts/run.py capabilities
```

The launcher uses Python 3. Use Blender for modeling and rendering, and FFmpeg for frame extraction and overlays. The PDF template needs ReportLab, Pillow, pypdf and fonts that cover the selected language. Tools are discovered via `PATH` or a local, untracked `local.json`. The command examples primarily use Windows PowerShell.

The detailed guides are in Chinese.

- [Tool setup and commands](references/tools.md) · [Optional base meshes](references/bases.md)
- [Guide layout and indexing](references/model-guide.md) · [Reference alignment](references/alignment.md) · [Tutorials and verification](references/tutorials.md)

## License and assets

The skill, scripts and documentation are licensed under [MPL-2.0](LICENSE). Nyxie’s design, artwork and renders are shown for demonstration and are excluded from that license. The repository does not include the character project, source meshes or textures. The [base mesh manifest](references/bases.json) lists sources and import settings. Check the terms for each third-party asset before use.
