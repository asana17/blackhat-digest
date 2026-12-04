# 読む順番

毎週3本処理する。うち1本は「過去の重要な発表」から、残りはそれ以外の節の上から選ぶ。月1回のワークフロー(refill-queue.yml)が、Black Hatなどのセキュリティ会議から重要な発表を該当する回の節に追加し、未処理が40本を超えたら重要度の低いものを外す。「過去の重要な発表」は年1回のワークフロー(refill-classics.yml)が、まだ記載のない重要な発表を追加する。手で追加・並べ替え・削除してもよい。

書式: `- [ ] 年 | イベント | [タイトル](資料URL)`(URLが不明ならタイトルだけ)
状態: `[ ]` 未処理、`[x]` 処理済み、`[?]` 資料が見つからない

## Black Hat Europe 2026

- [ ] 2026 | bh-eu | Unlocking Cars in 2026: Reconstructing Firmwares Through RF Reverse Engineering
- [ ] 2026 | bh-eu | IonStack: 1-Click Browser to Kernel Full-Chain to Get Root Shell on Android 17
- [ ] 2026 | bh-eu | The Core Was Suppressed, the Uncore Was Not: Leaking Intel Confidential Computing Secrets from Outside the Core
- [ ] 2026 | bh-eu | From Wind Farm to CHP Plant: The Story of Lateral Movement in a Polish Energy Sector Attack

## USENIX Security 2026

- [x] 2026 | usenix-sec | [BLE Theft Auto: Evaluating the Security of Aftermarket BLE-based Automotive Remote Control Systems](https://www.usenix.org/system/files/usenixsecurity26-yu-jerry.pdf) → [summaries/2026-usenix-sec/automotive/ble-aftermarket-car-remote.md](summaries/2026-usenix-sec/automotive/ble-aftermarket-car-remote.md)

## DEF CON 2026

- [x] 2026 | defcon | [TEE.fail: Breaking Trusted Execution Environments via DDR5 Memory Bus Interposition](https://media.defcon.org/DEF%20CON%2034/DEF%20CON%2034%20presentations/DEF%20CON%2034%20-%20Daniel%20Genkin%2C%20Jalen%20Chuang%20-%20TEE.fail%20Breaking%20Trusted%20Execution%20Environments%20via%20DDR5%20Memory%20Bus%20Interposition%20-%20TEEFail%20v1.pdf) → [summaries/2026-defcon/cpu-hw/tee-fail-ddr5-interposition.md](summaries/2026-defcon/cpu-hw/tee-fail-ddr5-interposition.md)

## Black Hat USA 2026

- [ ] 2026 | bh-usa | [A 0-Click Exploit Chain for the Pixel 10](https://i.blackhat.com/BH-USA-26/Presentations/BHUS26-Silvanovich%20Jenkins-Exploit%20Pixel%2010-Sl.pdf)
- [ ] 2026 | bh-usa | [Pedal to the Bare Metal: Rehosting and Fuzzing the Tesla Wall Connector to Start a Worm](https://i.blackhat.com/BH-USA-26/Presentations/US-26-Scharnowski-Pedal_to_the_Bare_Metal.pdf)
- [ ] 2026 | bh-usa | Tracking the Trackers: How We Took Over 36 Million GPS Devices Protecting Children & Vehicles
- [ ] 2026 | bh-usa | [Tractor ECU RE: When a Noise Triggered Recall is Also a Security Patch](https://i.blackhat.com/BH-USA-26/Presentations/BHUS26-Gardiner-Tractor_ECU_RE-WP.pdf)
- [ ] 2026 | bh-usa | [One Click to System: Exploiting Bixby's Trust Model for Full Device Compromise](https://i.blackhat.com/BH-USA-26/Presentations/BHUS26-Valsamaras%20and%20Gannon-One%20Click%20to%20Syst.pdf)
- [ ] 2026 | bh-usa | [!secure: A Single Wrong Negation to Root Linux and Escape Managed Containers](https://i.blackhat.com/BH-USA-26/Presentations/US-26-MADANI-NotSecure-A-Single-Wrong-Negation_REV01.pdf)
- [ ] 2026 | bh-usa | [Tiny Chips, Big Leaks: Breaking TrustZone-M with Single-Stepping Attacks](https://i.blackhat.com/BH-USA-26/Presentations/USA26-Rodrigues-Tiny-Chips-Big-Leaks.pdf)
- [ ] 2026 | bh-usa | [Exploring the EL2 Attack Surface: From Vulnerability to Full System Compromise (ON-DEMAND ONLY)](https://i.blackhat.com/BH-USA-26/Presentations/BHUS26-Resery-Exploring-the-EL2-Attack-Surface.pdf)
- [ ] 2026 | bh-usa | [Spaghettifying DRAM: Breaking Everything with Memory Collision Exploitation (ON-DEMAND ONLY)](https://i.blackhat.com/BH-USA-26/Presentations/US-26-Domas-Spaghettifying-DRAM-REV01.pdf)
- [ ] 2026 | bh-usa | [Breaking Hardware CFI with Sigreturn](https://i.blackhat.com/BH-USA-26/Presentations/BHUS26-Ben-Bassat-Breaking-Hardware-CFI-with-Sigreturn-Slides-%20REV-01.pdf)
- [ ] 2026 | bh-usa | Breaking Recently Deployed Spectre v2 Mitigations: A Novel Attack Primitive
- [ ] 2026 | bh-usa | [GPUBreach: Privilege Escalation Attacks on GPUs Using Rowhammer](https://i.blackhat.com/BH-USA-26/Presentations/US-26-LinYanDing-GPUBreachPrivilegeEscalationA.pdf)

## IEEE S&P 2026

- [ ] 2026 | ieee-sp | [Battering RAM: Low-Cost Interposer Attacks on Confidential Computing via Dynamic Memory Aliasing](https://batteringram.eu/batteringram.pdf)
- [ ] 2026 | ieee-sp | [Phoenix: Rowhammer Attacks on DDR5 with Self-Correcting Synchronization](https://comsec-files.ethz.ch/papers/phoenix_sp26.pdf)
- [ ] 2026 | ieee-sp | [VMScape: Exposing and Exploiting Incomplete Branch Predictor Isolation in Cloud Environments](https://comsec-files.ethz.ch/papers/vmscape_sp26.pdf)
- [ ] 2026 | ieee-sp | [Enter, Exit, Page Fault, Leak: Testing Isolation Boundaries for Microarchitectural Leaks](https://arxiv.org/pdf/2507.06039)

## Black Hat Asia 2026

- [ ] 2026 | bh-asia | [Practical Attacks Against Smartphone Boot ROMs](https://i.blackhat.com/Asia-26/Presentations/BHAS26-Wade-Practical-Attacks-REV01.pdf)
- [ ] 2026 | bh-asia | [Qualcomm BootROM: A Journey Through Sahara](https://i.blackhat.com/Asia-26/Presentations/BHAS26-Kozlov-Anufrienko-Qualcom-REV01.pdf)
- [ ] 2026 | bh-asia | [The Rentable IoT Meltdown: Mass Scale Hijacking of Shared Mobility and EV-Charging Fleets](https://i.blackhat.com/Asia-26/Presentations/BHAS26-Shi-The%20Rentable%20IoT.pdf)
- [ ] 2026 | bh-asia | [WhisperPair: A Security Analysis of Google Fast Pair](https://i.blackhat.com/Asia-26/Presentations/BHAS26-Wyns-WhisperPair-A-Securi.pdf)
- [ ] 2026 | bh-asia | [AirSnitch: Breaking Client Isolation in Wi-Fi Networks](https://i.blackhat.com/Asia-26/Presentations/Asia-26-Vanhoef-AirSnitch-Breaking-Client-Isol.pdf)

## ACM CCS 2025

- [ ] 2025 | ccs | [Pixnapping: Bringing Pixel Stealing out of the Stone Age](https://www.pixnapping.com/pixnapping.pdf)
- [ ] 2025 | ccs | [Don't Look Up: There Are Sensitive Internal Links in the Clear on GEO Satellites](https://satcom.sysnet.ucsd.edu/docs/dontlookup_ccs25_fullpaper.pdf)

## DEF CON 2025

- [ ] 2025 | defcon | [ReVault! Compromised by your Secure SoC](https://media.defcon.org/DEF%20CON%2033/DEF%20CON%2033%20presentations/Philippe%20Laulheret%20-%20ReVault%20Compromised%20by%20your%20Secure%20SoC.pdf)
- [ ] 2025 | defcon | [Unexpected Connections: How a Vulnerability in Obscure Dealer Software Could Have Unlocked Your Car from Anywhere](https://media.defcon.org/DEF%20CON%2033/DEF%20CON%2033%20presentations/Eaton%20Zveare%20Roshan%20Piyush%20-%20Unexpected%20Connections%20How%20a%20vulnerability%20in%20obscure%20dealer%20software%20could%20have%20unlocked%20your%20car%20from%20anywhere.pdf)

## Black Hat USA 2025

- [ ] 2025 | bh-usa | [Racing for Privilege: Leaking Privileged Memory From Any Intel System Using a Microarchitectural Race Condition](https://i.blackhat.com/BH-USA-25/Presentations/Ruegge-Racing-For-Privilege.pdf)
- [ ] 2025 | bh-usa | [Uncovering 'NASty' 5G Baseband Vulnerabilities through Dependency-Aware Fuzzing](https://i.blackhat.com/BH-USA-25/Presentations/BHUS25-Ranjbar.pdf)
- [ ] 2025 | bh-usa | [Breaking Chains: Hacking Android Key Attestation](https://i.blackhat.com/BH-USA-25/Presentations/US-25-Gonzalez-BreakingChains-Hacking-Android-Key-Attestation-Wednesday.pdf)
- [ ] 2025 | bh-usa | [Ghosts in the Machine Check - Conjuring Hardware Failures to Breach CPU Privilege Boundaries](https://i.blackhat.com/BH-USA-25/Presentations/US-25-Domas-Ghosts-in-the-Machine-Check-Wednesday.pdf)
- [ ] 2025 | bh-usa | [Shade BIOS: Unleashing the Full Stealth of UEFI Malware](https://i.blackhat.com/BH-USA-25/Presentations/USA-25-Matsuo-Shade-BIOS-Unleashing-the-Full-Stealth-of-UEFI-Malware-Wednesday-V2.pdf)

## Black Hat Asia 2025

- [ ] 2025 | bh-asia | [Remote Exploitation of Nissan Leaf: Controlling Critical Body Elements from the Internet](https://i.blackhat.com/Asia-25/Asia-25-Evdokimov-Remote-Exploitation-of-Nissan-Leaf.pdf)
- [ ] 2025 | bh-asia | [Double Tap at the Blackbox: Hacking a Car Remotely Twice with MiTM](https://i.blackhat.com/Asia-25/Asia-25-Cao-DoubleTap-Blackbox.pdf)
- [ ] 2025 | bh-asia | [Watch Your Phone: Novel USB-Based File Access Attacks Against Mobile Devices](https://i.blackhat.com/Asia-25/Asia-25-Draschbacher-Watch-Your-Phone.pdf)
- [ ] 2025 | bh-asia | [KernelSnitch: Leaking Kernel Heap Pointers by Exploiting Software-Induced Side-Channel Leakage of Kernel Hash Tables](https://i.blackhat.com/Asia-25/Asia-25-Maar-KernelSnitch.pdf)

## 過去の重要な発表

- [x] 2015 | bh-usa | [Remote Exploitation of an Unaltered Passenger Vehicle](https://www.ioactive.com/pdfs/IOActive_Remote_Car_Hacking.pdf) → [summaries/2015-bh-usa/automotive/jeep-remote-exploitation.md](summaries/2015-bh-usa/automotive/jeep-remote-exploitation.md)
- [x] 2015 | bh-usa | [Stagefright: Scary Code in the Heart of Android](https://blackhat.com/docs/us-15/materials/us-15-Drake-Stagefright-Scary-Code-In-The-Heart-Of-Android.pdf) → [summaries/2015-bh-usa/android/stagefright-android-media.md](summaries/2015-bh-usa/android/stagefright-android-media.md)
- [ ] 2017 | bh-usa | [Free-Fall: Hacking Tesla from Wireless to CAN Bus](https://www.blackhat.com/docs/us-17/thursday/us-17-Nie-Free-Fall-Hacking-Tesla-From-Wireless-To-CAN-Bus-wp.pdf)
- [ ] 2017 | bh-usa | [Broadpwn: Remotely Compromising Android and iOS via a Bug in Broadcom's Wi-Fi Chipsets](https://www.blackhat.com/docs/us-17/thursday/us-17-Artenstein-Broadpwn-Remotely-Compromising-Android-And-iOS-Via-A-Bug-In-Broadcoms-Wifi-Chipsets-wp.pdf)
- [ ] 2020 | bh-usa | Ripple20 (Treck TCP/IP stack)
- [ ] 2014 | bh-usa | BadUSB - On Accessories that Turn Evil
- [ ] 2014 | bh-usa | A Survey of Remote Automotive Attack Surfaces
- [ ] 2013 | bh-usa | A Tale of One Software Bypass of Windows 8 Secure Boot
- [ ] 2023 | bh-eu | LogoFAIL: Security Implications of Image Parsing During System Boot
- [ ] 2015 | bh-usa | [Exploiting the DRAM Rowhammer Bug to Gain Kernel Privileges](https://www.blackhat.com/docs/us-15/materials/us-15-Seaborn-Exploiting-The-DRAM-Rowhammer-Bug-To-Gain-Kernel-Privileges-wp.pdf)
- [ ] 2018 | bh-usa | Meltdown: Basics, Details, Consequences
- [x] 2022 | bh-usa | [Cautious! A New Exploitation Method! No Pipe but as Nasty as Dirty Pipe (DirtyCred)](https://i.blackhat.com/USA-22/Thursday/US-22-Lin-Cautious-A-New-Exploitation-Method.pdf) → [summaries/2022-bh-usa/linux/dirtycred-kernel-credential-swap.md](summaries/2022-bh-usa/linux/dirtycred-kernel-credential-swap.md)
