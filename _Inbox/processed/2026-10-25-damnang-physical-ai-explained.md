---
title: "Physical AI Explained: How Intelligent Machines Work and What They Mean for Semiconductor Investors"
author: Damnang
publication: Damnang Research
url: https://www.damnang.com/p/physical-ai-explained
published: 2026-10-23
audience: only_subscribers (user is subscriber; fetched via signed-in box browser)
gmail_message_id: 1a170752dd38bc14
source_type: deep-dive
---

Oct 23, 2026




In June 2024, NVIDIA CEO Jensen Huang presented Physical AI as the next stage of AI in his COMPUTEX keynote. His vision was for AI to understand the laws of physics and work alongside people in shared spaces.

Yet for many of us, the term may bring little to mind beyond humanoid robots. What distinguishes the robots that have existed for decades from the Physical AI being discussed today?

How could Physical AI change our society?

And which parts of this emerging field deserve closer attention before it becomes widespread?


This article begins with a detailed explanation of what Physical AI is and how it works.

It thened divides the technology into layers, connecting each layer’s role with the semiconductors it requires and the companies that supply them.

Finally, it uses that technical foundation to develop a practical perspective on investing in the field. For anyone interested in the future of AI investing, this is a useful place to start.

Disclaimer

This article is for informational purposes and does not recommend buying or selling any security. Company and market figures are drawn from public sources. Readers are responsible for their own investment decisions.

1. Physical AI turns perception and decisions into machine movement
Physical AI systems use sensors to understand their surroundings and AI to decide how a machine should move.

Cameras and other sensors provide information, AI determines an action, and control systems translate that action into physical movement.

Sensors then measure the result so the system can adjust its next action.

Adding AI perception and decision making to automation allows machines to adjust their behavior to changing conditions instead of simply repeating a fixed sequence. Because these systems move physical machines, response time and safety matter alongside the accuracy of their decisions.

These capabilities apply to vehicles and industrial equipment as well as humanoid robots.

Physical AI applications and deployment stages


Figure 1. Major applications of Physical AI. The images are generated in a photorealistic style. The autonomous surgery example refers to research on tissue outside the body.
2. Commercial deployment and revenue across machine categories
Reported revenue across selected businesses


The installed base of industrial robots exceeds five million
Industrial robots that perform repetitive factory tasks already have a substantial installed base. New installations reached 603,307 units in 2025, worth $18.6 billion, while more than five million robots were in operation. These figures cover the entire industrial robot market, including conventional automation. Robots that use general purpose learned models to carry out complex tasks are still being demonstrated and validated in the field.

Driver assistance chips ship at scale as robotaxis expand commercial service
In automobiles, semiconductors for driver assistance functions are already shipping in large volumes. Mobileye shipped 10 million driver assistance chips in the second quarter of 2026, and its total company revenue was $508 million.

Robotaxis without drivers are also expanding commercial operations. Waymo provides at least 500,000 paid rides per week in 15 US cities. Tesla also operates a paid robotaxi service in parts of Texas and Florida.

Transport and cleaning lead deployment in logistics and service robots
Warehouses offer favorable conditions for deploying the same automation equipment repeatedly because work areas, routes and the range of goods handled can be defined and limited. Amazon has deployed more than one million robots since 2012. Symbotic, a supplier of warehouse automation equipment, reported revenue of $720.8 million for the quarter ended June 2026, up 22% from a year earlier.

Moving goods and cleaning floors are major applications in commercial buildings and workplaces. The IFR reported approximately 250,000 professional service robots sold in 2025, an increase of 24%. Transport robots accounted for 117,500 units, or 47% of the total.

Research and education account for a large share of humanoid shipments
Humanoids use a body structure similar to the human form so they can operate in spaces and use tools designed for people. According to CCID, global shipments rose from approximately 17,000 units in 2025 to about 19,100 in the first half of 2026 alone. These totals include products for research and education. More than 70% of the 5,215 humanoids Unitree sold in 2025 were intended for those uses.

Drones generate commercial revenue in defense and public safety
Drones are used for reconnaissance, infrastructure inspection and emergency response, with substantial revenue accruing to suppliers serving defense demand. AeroVironment reported revenue of $1.9768 billion for the fiscal year ended April 2026. Its uncrewed systems segment, which includes drones, contributed 77% of fourth quarter revenue. In public safety, Skydio says it supplies drones to more than 1,200 police and fire agencies in the United States.

Automation of specific tasks is expanding in agriculture and mining
In agriculture, AI identifies weeds so chemicals can be sprayed only where needed. Deere’s See & Spray was used on more than five million acres during the 2025 growing season and, according to the company, reduced herbicide use by an average of about 50%. In mining, large trucks operate without drivers within defined work areas. Komatsu put its 1,000th autonomous haul truck into service in April 2026.

Surgeon controlled systems dominate the commercial surgical robot market
Today’s surgical robot market is centered on systems operated directly by surgeons. The global installed base of da Vinci systems reached 12,094 at the end of September 2026. Their manufacturer, Intuitive Surgical, reported revenue of $10.0647 billion in 2025. Research into autonomous surgery includes systems that perform selected tasks on tissue outside the body.

In stationary equipment, AI is used for visual inspection and cooling control
In factories, machine vision that uses cameras and image processing to check product defects or positions is widely used. Cognex, which supplies related equipment and software, had revenue of $994 million in 2025. One application that directly controls equipment is data center cooling, and Google has used AI to control cooling equipment since 2018.

Industry Insight

Amazon’s plans for humanoid robots in the home

According to an Amazon AI engineer I recently met, Amazon is actively pursuing humanoid robots for the home, with internal goals of launching within three years and completing the rollout within five years. The engineer said its AI research is also placing more weight on the general purpose AI model team in line with this direction.

Tesla’s plan?

People in the industry say Tesla may also have some interesting news about humanoid robots before the end of this year. If it shows what Optimus can do in real environments without human assistance, we may get a clearer idea of how close it is to commercial use.

Apple?

Another interesting story involves Apple. There is talk that Apple is developing a home device that adds a robotic arm to its recently announced HomeView, responding to a user’s voice and turning its screen toward them. Considering Apple’s ecosystem connecting the iPhone, Siri, and devices around the home, this seems like a fairly plausible direction.

3. Eight technology layers and their semiconductor requirements
The structure below divides everything from training infrastructure to the operation of finished machines into eight technology areas.

The sensors, computing performance, number of driven axes and safety architecture required depend on the machine’s use, so the actual component configuration does not follow this division exactly.

Physical AI system architecture


First, the robot learns how to perform tasks from data
Developers use records of people controlling robots, videos of actual work, and data created in virtual environments for training. These records include where the robot grasped a box, how it moved its arm, and whether it moved the box successfully. Through this data, the robot learns the relationship between what it sees and the movements it should perform.

The data center that carries out this training is the training infrastructure (L1), and the result of training is an AI model (L2). The data center uses AI accelerators such as GPUs to handle large amounts of computation, along with high bandwidth memory, or HBM, to supply the required data quickly. The trained model runs either inside the machine or on a server connected through a network.

Sensors read the current state, and AI decides the next movement
Once deployed, the robot uses sensors (L6) to check the position of the box and the state of its own arm. Cameras help identify the shape and position of the box, while sensors in the joints and hands report where the arm is and how firmly it is gripping the box. The AI model uses this information and the task instruction to calculate where to move the arm.

AI chips and memory (L3) run the model inside the device. Memory capacity is the space available for the model and working data, while bandwidth is the amount of data that can be transferred each second. Even with high computing performance, execution speed is limited if data cannot be supplied in time. In a robot, the next movement must be calculated within the required time while staying within power and heat limits.

Drive circuits and mechanical components produce the movement
The movement targets set by AI are sent to the drive circuits (L5). Control chips compare the current joint position with the target position, and power semiconductors adjust the current flowing through the motor accordingly. This changes the motor’s torque, or turning force, and speed to move the arm to the target position.

Actuators (L7), including motors and gear reducers, transfer this force to the joints. A gear reducer slows the motor’s rotation while increasing the torque available to lift a heavy object. As sensors measure the actual position and force during movement, the controller adjusts the motion based on those readings. This joint control continues while AI calculates new movement targets.

How a robot moves through sensing, AI decisions, motor control and actuators, with direct feedback and safety monitoring


Safety control limits movement when something goes wrong
The chips that calculate movements and the sensors can also fail. Safety control (L4) monitors the state of the equipment separately from AI’s movement calculations. If a motor overheats or a sensor signal is lost, the system is designed to limit speed or stop movement without waiting for AI’s next decision.

The way a machine stops safely also depends on its design. Suddenly cutting power to a robot holding a heavy box could cause it to drop the box, so the robot may need to stop while continuing to support the load. Safety control chips and fault detection circuits identify problems and control the drive system so that it stops safely.

In the finished machine, all these functions work together to complete a task
Companies responsible for finished machines and their operation (L8) configure these technologies for the working environment. For a warehouse robot, this means arranging sensors and actuators to suit the aisles and box sizes, and designing for safe operation alongside people. After installation, they continue checking whether tasks are completed properly and why faults occur, while maintaining the equipment and improving the software.

An autonomous vehicle controls steering and braking instead of an arm, while a drone controls propellers. Although the moving parts differ, the process of sensing the current state and adjusting movement based on calculations is shared. Each machine needs different performance and movements, so its semiconductor and component configuration also differs.

4. How Physical AI generates revenue
Revenue from Physical AI begins before machines are sold.

To train models and test their behavior in virtual environments, developers buy computing equipment for training infrastructure (L1) or use the cloud.

This is the stage where NVIDIA and AMD supply GPUs. Revenue here depends more on the scale of research and computing usage than on the number of robots sold. However, the same equipment is also used to develop other types of AI, so total data center revenue cannot be treated as Physical AI revenue.

Physical AI supplier map with product roles, broad compute coverage and memory suppliers


Once a design is finalized and machine production begins, spending moves to purchases of components that go into each device.

Device compute (L3) includes NVIDIA, AMD, Intel and Qualcomm, as well as suppliers serving automotive and embedded applications. The products they offer differ, but each supplier’s revenue depends on the number of machines its customers produce and the value of the products actually selected.

The company supplying development equipment is not always the company supplying chips for production machines.

Each machine also contains products from several suppliers beyond compute. Power and control products and sensors (L4~L6) from suppliers such as Infineon and TI are purchased alongside mechanical joint components (L7). One supplier may provide several functions, and integrated products may replace separate components. The number of joints or sensors therefore cannot be directly translated into a particular supplier’s unit sales. The actual component configuration and supply agreements determine the revenue earned from each machine.

Memory suppliers also participate in these component purchases. Micron, Samsung and SK hynix can supply products across different computing platforms. Their revenue is affected by the number of devices, memory capacity per device, product mix and prices. Even with the same number of machines deployed, memory spending varies with the model used and the range of tasks processed inside each device.

After finished machines (L8) are installed at customer sites, additional revenue depends on how the business operates. Some businesses earn revenue from selling machines, while others continue to generate revenue through software fees, maintenance or consumables. Intuitive Surgical’s surgical instruments are an example of how usage of installed machines leads to subsequent purchases.

Revenue from robot AI models (L2) also depends on whether developers charge a separate fee or use the models to support sales of their own machines. Even within the same Physical AI market, revenue can be tied to development spending, production volume or usage of installed machines, depending on the company.

5. What changes could lead to a rerating
I expect the share prices of Physical AI companies to diverge according to how much actual adoption changes each company’s earnings outlook.

In the early stages, product announcements and new customers can be enough to raise expectations. As commercialization progresses, those expectations will become more concrete through actual revenue and profitability.

Share price performance could then differ more widely even among companies in the same field.

Business foundations, earnings drivers and valuation criteria across Physical AI suppliers


The first catalyst for a change in earnings expectations comes when customer production plans turn into concrete orders. Once delivery schedules and purchase volumes are set, and existing customers place additional orders, the basis for estimating future revenue becomes clearer. This change can be reflected in share prices before the revenue is recognized in financial results.

I think expansion by early customers provides more evidence of the industry’s growth potential than an initial product launch.

The size of a rerating will also depend on the size of the company. At a large semiconductor company, rapid growth in early robotics revenue may still have only a small effect on total earnings. In that case, investors may reassess how long new businesses can sustain growth, with less emphasis on the immediate earnings contribution. At companies where the new business represents a larger share, rising orders can change the overall earnings outlook more substantially, but delays in customer production can have a similarly large impact. The growth rate of a new market and the earnings growth rate of an individual company therefore need to be calculated separately.

I expect pressure to lower selling prices to increase as adoption expands. Companies that reduce manufacturing, installation and support costs per machine by more than the reduction in selling price can increase profit per machine as deployment grows. If those costs exceed the selling price on each sale, higher shipments could increase funding needs. When sustained orders and improving profitability are confirmed together, investors have a basis for raising earnings estimates and applying a higher multiple to those earnings.

Of course, investment returns depend on how much of this change is already reflected in the current price. If earnings after a recovery in the existing business can support the current price, while estimates include little new demand, production orders could lift both the earnings outlook and valuation multiples. When the price already assumes rapid adoption and a high market share, actual business performance needs to exceed those expectations to provide a stronger basis for further upside. This is why the company that succeeds first technologically may differ from the company that delivers the higher investment return.

Personally, I think a series of announcements about broader adoption later this year and early next year could trigger a rebound and rerating in semiconductor and AI stocks.
