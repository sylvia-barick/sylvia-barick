<h1 align="center">Hi, I'm Sylvia Barick 👋</h1>

<p align="center">I build AI tools, blockchain apps and browser games, and put them online for people to use.</p>

## About me

- **AI and Web3 builder** who takes ideas from hackathon prototype to live product
- Built **[PAWnic](https://pawnic.djyo.tech/)**, a multiplayer game live on Stellar Mainnet, with **1,700+ on-chain payments from 140+ wallets** during its testnet beta
- Built **Reflow**, a payment recovery agent for Razorpay that checks every action against safety rules before it runs
- **Open source contributor** with code merged into [ethereum.org](https://github.com/ethereum/ethereum-org-website/pull/20221) and [Selfgraph](https://github.com/hydra-db/selfgraph/pull/2143), and fixes submitted to Bitcoin Dev Kit, TanStack, Graphify and AOSSIE's Perspective
- Won the **Tech Triad Hackathon at IIT Kharagpur** and organized Smart Make-A-Thon
- Part of the **ETHKolkata growth team**, helping grow the local Ethereum community
- Studying **B.Tech CSE (AI & ML)**, 2024 to present, **CGPA 8.8**

## Projects

### AI and automation

| Project | What it does | Built with | Links |
|---|---|---|---|
| **Reflow** | Works out why a Razorpay payment failed and picks a recovery action. A separate verifier blocks any action that breaks a safety rule. | Python, FastAPI, scikit-learn, SQLite | [Code](https://github.com/sylvia-barick/reflow) |
| **Provenance** | Pulls team decisions out of Discord chats and stores them in a searchable knowledge graph. | Next.js, TypeScript, Gemini, HydraDB | [Live](https://prova-9zmp.vercel.app/)&nbsp;·&nbsp;[Code](https://github.com/sylvia-barick/prova) |
| **Sentinel** | Learns the rules of a payment flow from one correct example, then finds the exact step where a broken one fails. | Python, Claude API | [Code](https://github.com/sylvia-barick/Sentinel) |
| **AEGIS** | AI agents that detect and verify disasters, then release relief funds on a blockchain testnet. | TypeScript, AI agents, Ethereum Sepolia | [Live](https://aegis-amber.vercel.app)&nbsp;·&nbsp;[Code](https://github.com/sylvia-barick/aegis) |
| **Mindpal** | Platform for early autism detection and support, combining EEG analysis, VR and IoT. | TypeScript, React, VR | [Live](https://mindpal222.vercel.app)&nbsp;·&nbsp;[Code](https://github.com/sylvia-barick/mindpal222) |

### Web3

| Project | What it does | Built with | Links |
|---|---|---|---|
| **PAWnic** | Real-time multiplayer game where players buy in, pass a ticking cat, and survivors are paid out on-chain. 1,700+ testnet payments from 140+ wallets, and live on Mainnet. | Next.js, TypeScript, Supabase, Stellar | [Live](https://pawnicmainnet.djyo.tech/)&nbsp;·&nbsp;[Code](https://github.com/sylvia-barick/pawnic) |
| **Confidential Splits** | Splits group expenses while keeping each person's balance private with zero-knowledge proofs. | TypeScript, React, Midnight, Compact | [Live](https://midlev4.vercel.app)&nbsp;·&nbsp;[Code](https://github.com/sylvia-barick/confidential_splits) |
| **SplitStellar** | Splits cross-border expenses and reduces the number of payments needed to settle up. | Next.js, Rust, Soroban, Stellar | [Live](https://splitstellar-one.vercel.app)&nbsp;·&nbsp;[Code](https://github.com/sylvia-barick/splitstellar) |
| **Umbra** | Options trading protocol made of five smart contracts, deployed on Stellar testnet. | Rust, Soroban, TypeScript | [Code](https://github.com/sylvia-barick/umbra) |
| **AutoPay Agent** | Manages and pays subscriptions through a Telegram bot, with budget limits and gasless payments. | React, Node.js, MongoDB, MetaMask | [Live](https://autopay-frontend-rouge.vercel.app/)&nbsp;·&nbsp;[Code](https://github.com/sylvia-barick/autopay_agent) |

## Games

All of these run in the browser. Click a picture to play.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://glimmerwing-grove.vercel.app"><img alt="Glimmerwing Grove title screen" src="https://raw.githubusercontent.com/sylvia-barick/Glimmerwing-Grove-game/HEAD/docs/screenshots/title.jpg"></a><br>
      <b>Glimmerwing Grove</b><br>
      Pixel-art fairy platformer with 36 levels, 6 realms and 6 bosses.<br>
      <i>Phaser 4, TypeScript</i><br>
      <a href="https://glimmerwing-grove.vercel.app">Play</a> · <a href="https://github.com/sylvia-barick/Glimmerwing-Grove-game">Code</a>
    </td>
    <td width="50%" valign="top">
      <a href="https://pawnic.djyo.tech/"><img alt="PAWnic start screen" src="https://raw.githubusercontent.com/sylvia-barick/sylvia-barick/main/assets/pawnic.jpg"></a><br>
      <b>PAWnic</b><br>
      Real-time multiplayer "hot potato" with a cat: pass it in time and survive to win a share of the on-chain prize pool.<br>
      <i>Next.js, Supabase, Stellar</i><br>
      <a href="https://pawnic.djyo.tech/">Play</a> · <a href="https://github.com/sylvia-barick/pawnic">Code</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://tanrun.vercel.app"><img alt="TanRun jungle zone" src="https://raw.githubusercontent.com/sylvia-barick/TanRun/HEAD/docs/screenshots/Jungle.png"></a><br>
      <b>TanRun</b><br>
      3D endless runner through four zones, with power-ups and missions.<br>
      <i>Unity 6, C#, WebGL</i><br>
      <a href="https://tanrun.vercel.app">Play</a> · <a href="https://github.com/sylvia-barick/TanRun">Code</a>
    </td>
    <td width="50%" valign="top">
      <a href="https://penguingame-blond.vercel.app"><img alt="Penguin Grenade Blitz gameplay" src="https://raw.githubusercontent.com/sylvia-barick/Penguin_game/HEAD/docs/screenshot.jpg"></a><br>
      <b>Penguin Grenade Blitz</b><br>
      3D arcade defence game: stop endless waves of orcas with snow-grenades.<br>
      <i>Three.js, TypeScript</i><br>
      <a href="https://penguingame-blond.vercel.app">Play</a> · <a href="https://github.com/sylvia-barick/Penguin_game">Code</a>
    </td>
  </tr>
</table>

## Open source contributions

### Pull requests

| Project | What the change does | Pull request | Status |
|---|---|---|---|
| **ethereum.org** | Keeps the "Copied" label visible for its full time after a repeat copy, with an end-to-end test | [#20221](https://github.com/ethereum/ethereum-org-website/pull/20221) | ![Status](https://img.shields.io/github/pulls/detail/state/ethereum/ethereum-org-website/20221?label=) |
| **Selfgraph** | Erasing a source now also removes its values from deleted relations and earlier edits (part 1 of 3) | [#2143](https://github.com/hydra-db/selfgraph/pull/2143) | ![Status](https://img.shields.io/github/pulls/detail/state/hydra-db/selfgraph/2143?label=) |
| **Selfgraph** | Also removes values that changed when entries were matched or de-duplicated (part 2 of 3) | [#2158](https://github.com/hydra-db/selfgraph/pull/2158) | ![Status](https://img.shields.io/github/pulls/detail/state/hydra-db/selfgraph/2158?label=) |
| **ethereum.org** | Moves the layer 2 data fetchers to a new API after the old one shut down | [#20269](https://github.com/ethereum/ethereum-org-website/pull/20269) | ![Status](https://img.shields.io/github/pulls/detail/state/ethereum/ethereum-org-website/20269?label=) |
| **ethereum.org** | Adds support for videos hosted on X, plus the Devcon 8 Mumbai video | [#19828](https://github.com/ethereum/ethereum-org-website/pull/19828) | ![Status](https://img.shields.io/github/pulls/detail/state/ethereum/ethereum-org-website/19828?label=) |
| **Bitcoin Dev Kit** (bdk-sp) | Stops eligible inputs being skipped, which left silent payments the receiver could never find | [#85](https://github.com/bitcoindevkit/bdk-sp/pull/85) | ![Status](https://img.shields.io/github/pulls/detail/state/bitcoindevkit/bdk-sp/85?label=) |
| **TanStack Pacer** | Fixes an async queue that stopped for good when taking items from the back | [#326](https://github.com/TanStack/pacer/pull/326) | ![Status](https://img.shields.io/github/pulls/detail/state/TanStack/pacer/326?label=) |
| **Graphify** | Stops git merges from silently deleting graph data | [#6325](https://github.com/Graphify-Labs/graphify/pull/6325) | ![Status](https://img.shields.io/github/pulls/detail/state/Graphify-Labs/graphify/6325?label=) |
| **Selfgraph** | Erasing a source also removes values left behind by merges and undone merges (part 3 of 3) | [#2159](https://github.com/hydra-db/selfgraph/pull/2159) | ![Status](https://img.shields.io/github/pulls/detail/state/hydra-db/selfgraph/2159?label=) |
| **Perspective** (AOSSIE) | Shows a clear error instead of made-up results when an article can't be analysed | [#212](https://github.com/AOSSIE-Org/Perspective/pull/212) | ![Status](https://img.shields.io/github/pulls/detail/state/AOSSIE-Org/Perspective/212?label=) |
| **Kolkata, an open city** (browser game) | Makes the city and its people look and move more realistically, with better lighting, weather and character animation | [#22](https://github.com/debojyoti10CC/kolkata-open-city/pull/22) | ![Status](https://img.shields.io/github/pulls/detail/state/debojyoti10CC/kolkata-open-city/22?label=) |

<!-- pull-requests:end -->

### Bugs reported

| Project | Bug | Issue | Status |
|---|---|---|---|
| **Floresta** (Bitcoin client) | Balance changes are not saved for transactions already in the address history | [#1581](https://github.com/getfloresta/Floresta/issues/1581) | ![Status](https://img.shields.io/github/issues/detail/state/getfloresta/Floresta/1581?label=) |
| **Bitcoin Dev Kit** (bdk-sp) | Recipients without an output are counted, so the receiver can't detect the payment | [#84](https://github.com/bitcoindevkit/bdk-sp/issues/84) | ![Status](https://img.shields.io/github/issues/detail/state/bitcoindevkit/bdk-sp/84?label=) |
| **Selfgraph** | Values from an erased source can still be read | [#2128](https://github.com/hydra-db/selfgraph/issues/2128) | ![Status](https://img.shields.io/github/issues/detail/state/hydra-db/selfgraph/2128?label=) |
| **ethereum.org** | The Devcon Mumbai video page still says Devcon 8 is upcoming | [#19825](https://github.com/ethereum/ethereum-org-website/issues/19825) | ![Status](https://img.shields.io/github/issues/detail/state/ethereum/ethereum-org-website/19825?label=) |
| **ethereum.org** | The "Copied" label disappears early when a code block is copied again | [#20220](https://github.com/ethereum/ethereum-org-website/issues/20220) | ![Status](https://img.shields.io/github/issues/detail/state/ethereum/ethereum-org-website/20220?label=) |
| **TanStack Pacer** | The async queue stops for good when taking items from the back | [#324](https://github.com/TanStack/pacer/issues/324) | ![Status](https://img.shields.io/github/issues/detail/state/TanStack/pacer/324?label=) |
| **ethereum.org** | Layer 2 data is frozen because the API it came from was shut down | [#20268](https://github.com/ethereum/ethereum-org-website/issues/20268) | ![Status](https://img.shields.io/github/issues/detail/state/ethereum/ethereum-org-website/20268?label=) |
| **Graphify** | Merging two git branches silently deletes graph data | [#6322](https://github.com/Graphify-Labs/graphify/issues/6322) | ![Status](https://img.shields.io/github/issues/detail/state/Graphify-Labs/graphify/6322?label=) |
| **Bitcoin Dev Kit** (bdk-sp) | Some eligible inputs are silently skipped, creating payments the receiver can't find | [#83](https://github.com/bitcoindevkit/bdk-sp/issues/83) | ![Status](https://img.shields.io/github/issues/detail/state/bitcoindevkit/bdk-sp/83?label=) |
| **Perspective** (AOSSIE) | The results page shows made-up scores and "All claims verified" when the analysis fails | [#211](https://github.com/AOSSIE-Org/Perspective/issues/211) | ![Status](https://img.shields.io/github/issues/detail/state/AOSSIE-Org/Perspective/211?label=) |
| **Selfgraph** | Some values of an erased source still remain after a merge is undone | [#2293](https://github.com/hydra-db/selfgraph/issues/2293) | ![Status](https://img.shields.io/github/issues/detail/state/hydra-db/selfgraph/2293?label=) |

<!-- bug-reports:end -->

## Achievements

- **Winner**, Tech Triad Hackathon, IIT Kharagpur
- **Most Innovative**, Hack Synthesis 2.0
- **Finalist**, Kshitij, IIT Kharagpur
- **Hackathons:** Hexafalls 2025, Craftncode 2024
- **Web3 programs:** Algorand Buildstation, Team1 Avalanche, Rise In (Celo and Stellar)

## Leadership and volunteering

- **Growth team**, ETHKolkata
- **Organizer**, Smart Make-A-Thon
- **Domain Lead and volunteer**, Smart Maker's Festival, 2024 and 2025
- **Core member and website creator**, Comicverse
- **Website creator** for Converge, Kolkata Film Festival, Smart Society Olympiad and Spell Bee
- **Volunteer** at Mechatronica, Innovacion and Smart Society Olympiad

## Tech stack

<p align="center"><b>Languages</b></p>
<p align="center"><img alt="Languages: ts, js, py, rust, cs, cpp, c" src="https://skillicons.dev/icons?i=ts,js,py,rust,cs,cpp,c"></p>

<p align="center"><b>Web and frameworks</b></p>
<p align="center"><img alt="Web and frameworks: react, nextjs, nodejs, express, fastapi, tailwind, vite" src="https://skillicons.dev/icons?i=react,nextjs,nodejs,express,fastapi,tailwind,vite"></p>

<p align="center"><b>AI, data and tools</b></p>
<p align="center"><img alt="AI, data and tools: sklearn, mongodb, supabase, firebase, docker, git, vercel" src="https://skillicons.dev/icons?i=sklearn,mongodb,supabase,firebase,docker,git,vercel"></p>

<p align="center"><b>Game development</b></p>
<p align="center"><img alt="Game development: unity, threejs" src="https://skillicons.dev/icons?i=unity,threejs"></p>

<p align="center"><b>Blockchain and Web3</b></p>
<p align="center">
  <img alt="Stellar" src="https://img.shields.io/badge/Stellar-3E4C59?style=flat-square&logo=stellar&logoColor=white">
  <img alt="Ethereum" src="https://img.shields.io/badge/Ethereum-3C3C3D?style=flat-square&logo=ethereum&logoColor=white">
  <img alt="Solana" src="https://img.shields.io/badge/Solana-9945FF?style=flat-square&logo=solana&logoColor=white">
  <img alt="Algorand" src="https://img.shields.io/badge/Algorand-2D7D8A?style=flat-square&logo=algorand&logoColor=white">
  <img alt="Midnight" src="https://img.shields.io/badge/Midnight-4B2E9E?style=flat-square">
</p>

## GitHub activity

<p align="center"><img alt="GitHub contribution streak" src="https://streak-stats.demolab.com?user=sylvia-barick&theme=transparent&hide_border=true&disable_animations=true"></p>

## Contact

The best ways to reach me:

- **Email:** taniabarick15@gmail.com
- **LinkedIn:** [Sylvia Barick](https://www.linkedin.com/in/sylvia-barick-081651321/)
- **X:** [@Sylviabarick](https://x.com/Sylviabarick)
- **Portfolio:** [sylvia-seven.vercel.app](https://sylvia-seven.vercel.app/)
- **GitHub:** [sylvia-barick](https://github.com/sylvia-barick)
