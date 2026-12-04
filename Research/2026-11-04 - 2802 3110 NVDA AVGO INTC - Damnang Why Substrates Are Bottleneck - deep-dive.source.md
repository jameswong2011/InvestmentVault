# Why Exactly Are Substrates the Bottleneck?

- Publication: Damnang Research
- Author: Damnang
- Date: 2026-11-04
- URL: https://www.damnang.com/p/why-exactly-are-substrates-the-bottleneck
- Audience: only_paid (email-token unlocked)
- source_words: 2159
- api_wordcount: 2132

---

- 
- (https://substackcdn.com/image/fetch/$s_!MqDY!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff1c22b60-2360-4f66-9218-3964fa3398b8_1731x909.png) 
 Substrates come up as a bottleneck in almost every recent semiconductor news. 
 In October, NVIDIA’s Jensen Hwang and, Intel’s Lip-Bu Tan named substrates as a key supply bottleneck. 
 And it’s not just them. 
 These days, you can hardly read a semiconductor news story without hearing about substrate bottlenecks.
 Okay, so we get it. 
 But do you know which substrates are we actually talking about?
 Semiconductor news uses the word substrate for wafers, interposers, package substrates, motherboards alike, so if you have no engineering background, it is so hard to understand the whole story. 
 In this article, I’m gonna explain the types of substrates and what they do, then looks at why AI chips use more substrate, why substrate supply cannot be expanded quickly, and why larger substrates yield fewer good units. 
 It then briefly covers where the supply chain is most blocked, which companies keep the profits, and who secures substrate supply. 
 I am confident that once you have read it, you will be able to tell for yourself which companies each piece of substrate news favors.
 
 This article is for informational purposes only and does not recommend buying or selling any security. Investors are responsible for their own investment decisions. NFA, DYOR. 
 Subscribe now (https://www.damnang.com/subscribe?)
 

## What kinds of substrates are there? 
 - 
- (https://substackcdn.com/image/fetch/$s_!fMg3!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7aa48e45-96ce-448b-836c-0e9e30302fe1_3200x2460.png) 
 A wafer substrate is the base material chips are built on. 
 Logic and memory are made on silicon wafers, 
 many of the lasers in data center optical links on InP (indium phosphide) wafers, 
 and some high-voltage power semiconductors on SiC (silicon carbide) wafers.
 An interposer is a layer that holds GPU dies and HBM, or several GPU dies, side by side and connects them with very fine wiring. Interposers are used because there are too many wires between the chips, packed too closely together. 
 For example, HBM4 has 2,048 pins just for data connecting with the GPU. Connecting that many pins right next to the GPU takes very fine, dense wiring, so a conventional package substrate cannot easily provide.
 Damnang’s Note 
 TSMC’s CoWoS (chip on wafer on substrate) is built around this interposer. 
 On the other hand, Intel’s EMIB uses no interposer and buries a small silicon bridge inside the package substrate, only under the spot where two chips meet.

 A package substrate is the board that connects a chip or an interposer to the motherboard. The industry also calls the package substrate an IC substrate. 
 High-performance chips such as CPUs, GPUs and switch chips use ABF substrates, whose insulating layers are made of a film called ABF. Memory and mobile chips mostly use BT substrates, made with BT resin.
 Damnang’s Note 
 ABF substrates are also called FC-BGA substrates because they are used in the FC-BGA (Flip Chip - Ball Grid Array) format.

 A PCB (printed circuit board) is a large board, such as a server motherboard, that carries several of these packages along with other components. PCBs and package substrates are both made by stacking copper wiring layers and insulating layers, but the package substrate is much smaller and its wiring is finer and denser.
 Of wafers, interposers, package substrates and PCBs, the one in shortest supply today is the ABF package substrate that connects AI chips to the motherboard. 
 Subscribe now (https://www.damnang.com/subscribe?)
 

## What does an ABF package substrate look like, and what does it do? 
 A package substrate consists of a core in the middle and build-up layers stacked above and below it. 
 The core is made from a copper-clad laminate (CCL), which is glass fiber cloth soaked in resin with copper foil bonded to both sides. Cores for AI chip substrates use T-glass, a premium glass fiber cloth with low thermal expansion. The build-up layers alternate, one layer at a time, between an insulating film called ABF (Ajinomoto Build-up Film) and copper wiring. 
 - 
- (https://substackcdn.com/image/fetch/$s_!OsMX!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F17056a0d-3416-4dc6-9e36-843659598b34_3200x2420.png) 
 The package substrate widens the spacing of tens of thousands of connections a little at each layer until it matches the motherboard. This is called fan-out. The more connections a chip has, the more layers are needed to carry the wiring. 
 - 
- (https://substackcdn.com/image/fetch/$s_!7GxL!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe7a3282a-dc66-4cee-8d6a-c8ca3f146a3d_3200x2640.png) 
 
 From here, I’ll take a closer look at why AI chips require more substrate capacity, 
 where the bottlenecks actually lie, 
 which parts of the substrate supply chain face the tightest constraints, 
 and how chipmakers are managing those constraints. 
 
 
 
 - 
- (https://substackcdn.com/image/fetch/$s_!E427!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F792f277b-7e3f-4e34-82d2-9ecd8b9da926_2400x1440.png) 
 Subscribe now (https://www.damnang.com/subscribe?)
 

## Why do AI chips use more substrate? 
 Each AI chip uses one package substrate, but that substrate gets larger and gains layers with every generation.
 Why do substrates get larger? 
 As I already mentioned above, the substrate grows with the interposer. 
 And the problem is AI chips on the interposer get larger as their compute grows. 
 Let’s say NVIDIA B200. 
 Each GPU die is close to the reticle limit of 858mm², the largest area a lithography tool can expose in one shot. Put two of these dies together with up to eight HBM stacks and the interposer reaches about 2,800mm².
 - 
- (https://substackcdn.com/image/fetch/$s_!B7kH!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb88208ef-3138-4dff-978d-1fd50752f460_3200x2498.png) 
 So why is a larger substrate a problem? 
 Because the larger the substrate, the fewer substrates a factory can turn out.
 Substrate makers typically build many substrates together on one 510×515mm panel and cut them apart at the end. It means capacity depends on the number of panels and the processing capability per panel.
 Let’s do the simple calculation. 
 With a 20mm margin at the panel edges and 3mm between substrates, a panel holds 16 substrates that are 100mm on a side but only 9 that are 120 to 150mm on a side. When the substrate grows from 100mm to 140mm, its area grows 1.96 times while the count per panel drops from 16 to 9. 
 Meaning, a 44% cut in substrate output.
 - 
- (https://substackcdn.com/image/fetch/$s_!prLD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F14f60d67-23b2-4401-8276-b47ff36d1be7_3200x2300.png) 
 The another problem is the count falls in steps as size increases. 
 In the figure below, going from 110mm to 120mm adds only 10mm, yet the count per panel drops from 16 to 9.
 - 
- (https://substackcdn.com/image/fetch/$s_!yfGI!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F13013255-4844-4b9c-baf6-b0357145b844_3200x2080.png) 
 On top of that, AI chip substrates gain layers at the same time as they gain area. 
 As the figure below describes, the more power a chip draws, the more current the substrate has to deliver to it, and the more copper layers (power layers) are needed to carry that current. 
 According to Ibiden’s substrate roadmap, it shows the side length growing from 80mm in 2025 to 130mm or more after 2030, and the build-up layers on each side of the core going from 9 to 14. More layers mean running the build-up process more times, so the number of substrates coming off the same line falls again.
 - 
- (https://substackcdn.com/image/fetch/$s_!5IV0!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F628fd396-5c68-46ed-b189-5abfa896eb29_3200x2784.png) 
 Damnang’s Note 
 Many chips besides GPUs use ABF substrates. Cloud providers’ ASICs (application-specific integrated circuits), server CPUs, network switch chips and AI chips for cars and robots all use them. Tesla has reportedly signed a contract to receive substrates for its self-driving chips and its Optimus humanoid robot from Samsung Electro-Mechanics for five years starting in 2029. The chips that go into AI servers are getting larger just like GPUs, so substrate demand grows faster than chip shipments.

 

## Why can’t substrate supply grow quickly? 
 Even when a company wants to add substrate capacity, a new factory takes two years from investment to mass production. 
 Even S.C. Chien (Unimicron) mentioned some key tools now take 30 months to arrive.
 As I already mentioned that AI chip substrates gain layers as they gain area. 
 And we need to know the rising layer count is another factor that pulls yield down.
 Build-up layers process is a bit difficult to understand, but just wanna describe how they are made. Generally we are using a semi-additive process, called as SAP. 
 - 
- (https://substackcdn.com/image/fetch/$s_!G1G7!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbb5ec811-aedc-4ef7-9f0a-6b6ab380ea05_3200x2740.png) 
 Now let’s say what happens as layers are added. 
 (Not sure it is correct comparison, but just imagine HBM process)
 The overall substrate yield is the probability of producing a single defect free layer, multiplied across all layers. 
 If a mature production line achieves a per layer yield of 99.5% for a 100 mm substrate, the yield for a 100 mm substrate with 20 layers would be about 90%. 
 For a 140 mm substrate with 24 layers and roughly twice the area, it would fall to 78%. 
 - 
- (https://substackcdn.com/image/fetch/$s_!jVZO!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F631937f7-a0c6-4e22-8002-fae282b26f25_3200x2280.png) 
 Another factor is warpage. 
 Warpage means the bending of a package caused by silicon and substrate expanding and shrinking by different amounts as temperature changes. 
 And severe warpage or repeated thermal cycling can cause some bumps to crack or detach. 
 To help control this, AI chip substrates typically use T-glass in the core, which has a coefficient of thermal expansion close to that of silicon, at around 2.8 ppm/°C.
 - 
- (https://substackcdn.com/image/fetch/$s_!xA7J!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fc9f208f6-0a0b-413a-80c6-3dd32aa293a5_3200x2200.png) 
 Damnang’s Note: Glass substrates 
 To reduce this bending, the industry is preparing glass core substrates, which replace the board in the middle of the substrate (the core) with a glass panel.
 But the process of drilling tiny holes in brittle glass and filling them with metal is not yet stable, so glass cores are still not used in the ground.
 In the news, glass substrate can also mean an interposer made of glass in place of silicon (a glass interposer) or a panel that supports wiring layers during panel processing and is then removed (a glass carrier). 
 - 
- (https://substackcdn.com/image/fetch/$s_!h_Zh!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ff2631c68-5618-4e61-bdc7-5dac75b59f61_3200x2640.png) 

 

## Where is the substrate supply chain most blocked? 
 Now, the substrate supply chain is most blocked at substrate makers’ build-up lines and at the T-glass that goes into the core.
 A substrate divides into the build-up layers above and below and the core in the middle, and different companies make each part.
 - 
- (https://substackcdn.com/image/fetch/$s_!HuKG!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5f54a46f-5558-4c36-8b6f-05823e5a8aeb_3200x3008.png) 
 Demand for build-up lines is growing much faster than capacity. 
 Ibiden estimates the demand for build-up processing rises 5.4 times until 2030. However, over the same period, Ibiden said they could doubles their capacity. 
 
 On the core side, T-glass is the bottleneck. 
 Nittobo alone makes about 90% of the world’s supply, its plants are already full, and large cloud and GPU companies booked most of this year’s premium supply early. CCL makers also say glass fiber cloth, more than their own plants, keeps them from producing more. As a result, substrate makers receive core CCL late and pay 30% more for it. 
 
 ABF film is not short today. 
 Ajinomoto denied reports of a price increase and has said its current plan can meet demand through 2030. 
 Damnang’s Note 
 I believe that from 2028, when Nittobo’s added capacity comes in, equipment deliveries and new line yields at build-up lines, more than glass fiber cloth, will set substrate supply. 
 If 2027 demand exceeds good-unit supply by 20% and demand grows 20% a year, the shortage of 100mm, 20-layer substrates ends in 2029 and the shortage of 140mm, 24-layer substrates in 2030. If demand grows 25% a year instead, or capacity grows only 30% a year, both slip by a year, to 2030 and 2031.

 

## Who secures substrate supply? 
 Substrate supply is secured by the company that designs the chip. 
 The chip company designs the substrate together with the substrate maker, qualifies the supplier and signs volume and price contracts. 
 Foundries such as TSMC and assembly and test companies such as ASE and Amkor then receive those substrates and assemble the packages. 
 For ordinary chips the assembly company sometimes buys the substrates on the chip company’s behalf. However, AI chip substrates are scarce, so chip companies buy them directly or reserve capacity with prepayments.
 - 
- (https://substackcdn.com/image/fetch/$s_!Kt5V!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F2918b21b-7c90-4fb2-beee-99a2a6da085f_2400x1440.png) 
 Based on disclosed contracts and management comments, Broadcom and NVIDIA have the most room. 
 Broadcom said it locked up T-glass and substrates early and has secured all the supply it needs for 2026 through 2028. 
 NVIDIA has agreements with three makers, Ibiden, Samsung Electro-Mechanics and Unimicron, and according to Nikkei it also booked T-glass early.
 The main problem is Intel.
 Based on the recent Intel earning call, they said they already has made a prepayment to Ibiden but still lacks enough substrates for its EMIB packages. And that’s why it cannot increase server CPU shipments. 
 EMIB substrates, which bury silicon bridges inside the substrate, were yielding only about 45% in the third quarter by industry estimates, and most of the 40% capacity addition arrives in the second half of 2027. 
 

## Conclusion 
 To see whether the shortage is ending, I will first check whether ABF substrate lead times (48~56 weeks) start to shrink. Around 2030, when the substrate line shortage eases, ABF film supply has less room to spare. 
 If substrates keep getting larger and adding layers after that, ABF film, which no other company can replace, is likely to become the next bottleneck. 
 And as bottlenecks like this settle in as production constraints, I expect the companies that can manage each part of their supply chain with room to spare to become more competitive. Going forward, I think it will be far more useful to watch how well each company manages its supply chain and build your investment view around that.
