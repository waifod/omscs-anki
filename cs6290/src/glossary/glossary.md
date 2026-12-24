# HPCA Glossary

Each term has one home entry, in the earliest lesson that explains it. What later lessons add is folded into the home entry as items labelled `(Lnn)`, and the home entry ends with an `Also in:` item listing the other lessons that have their own entry for the term. In those lessons the term appears as a stub: its heading carries the lesson label, and its only text is `See <term> (Lnn).`, pointing at the home entry. A stub makes no card.

## L01 Introduction

### Activity factor (alpha)
The fraction of a chip's transistors that switch in a given clock cycle. It is one factor of the active power formula and runs from 0 to 1.
- Example: alpha = 1 means every transistor switches every cycle (the extreme case); alpha = 0.1 means 10% switch per cycle.
- Formula: P = 1/2 * C * V^2 * f * alpha

### Cache
A small, fast memory close to the processor that holds recently used data, so that most accesses avoid the slow main memory. Caches are how processors cope with the memory wall.
- The lecture calls caches stairs over the memory wall: the processor mostly talks to fast caches, and only the rare accesses that miss in the cache go to slow main memory.
- Because memory latency improves only about 1.1x per generation while processor speed doubles, cache performance must improve every generation just to hold the effective gap steady.
- (L12) A small, fast store close to the processor that holds a limited subset of recently used memory contents, so most accesses avoid slow main memory. It must be fast, which forces it to be small.
  - Example: in the library analogy, borrowing the relevant books and keeping them at home, rather than visiting the library for each lookup or carrying the whole library home.
  - Its quoted size counts only data; valid, dirty, tag and LRU bits make the physical array larger.
- Also in: L12.

### Cache hit
An access whose data is found in the cache, so it does not wait for main memory.
- Contrast: Cache miss, where the data is not in the cache and the access goes to slow main memory.
- (L12) An access whose requested location is already in the cache. It is fast and does not touch main memory.
  - Formula: `Hit = (Tag == Block Number) & Valid Bit`, checked per line; in a set-associative cache the set hits if any of its lines hits (an OR across the ways).
- Also in: L12.

### Cache miss
An access whose data is not in the cache, so it must go to the slow main memory. Such accesses are rare, because the processor mostly talks to fast caches.
- Contrast: Cache hit, where the data is found in the cache.
- (L12) An access whose requested location is not in the cache. The processor fetches the block from main memory, which is slow, and copies it into the cache so later accesses to it can hit.
  - On a fill, the block's data goes into the line, its tag is written, and the valid bit is set to 1.
- Also in: L12.

### Capacitance (C)
The capacitance of the chip's circuitry, one factor of the active power formula. It is roughly proportional to chip area: a larger chip has more capacitance.
- Example: halving the area of a core halves its capacitance; putting two such cores on the die gives 2 x 0.5 = 1.0x the old total, so power is unchanged.
- (L15) The ability of a capacitor to hold charge. For a fixed gap between the plates, it is proportional to the area over which the plates overlap.
  - Formula: C proportional to A_overlap.
  - A larger DRAM capacitor keeps its value longer under leakage, but on a flat chip it costs proportionally more area.
  - Difference: L01 means the total capacitance of a chip's circuitry in the power formula; L15 means the capacitance of one DRAM cell capacitor.
- Also in: L15.

### Clock frequency (f)
The rate of the processor clock, typically in GHz. Dynamic power is linear in f.
- Example: raising f by 1.25x raises dynamic power by 1.25x.
- Higher frequency generally requires a higher supply voltage, so frequency and voltage pull against each other when trading speed for power.

### Computer architecture
The design of a computer that suits its intended purpose, by analogy with designing a building that suits its purpose. A desktop, a laptop and a phone have different purposes and so need different architectures.
- Its two goals: improve performance (speed, battery life, size, weight, energy efficiency) and improve abilities (new functionality such as 3D graphics, debugging support, security).
- The architect does not invent the underlying hardware; advances in fabrication and circuit design arrive from elsewhere and architecture turns them into better devices.
- Example: designing faster or more energy-efficient computers is architecture; designing faster transistors is device and fabrication engineering.

### Cost per chip
The cost of one working chip: the fixed cost of a processed wafer divided by the number of good chips on it. It grows faster than chip area, because larger chips fit fewer per wafer and a larger fraction of them fail.
- Formula: cost per chip = cost per wafer / good chips per wafer = cost per wafer / (chips on wafer x yield)
- Example: with a $5000 wafer and 10 defects, small chips (400 per wafer, 390 good) cost $12.82; large chips (4x area, 96 per wafer, 86 good) cost $58.14, about 4.5x; huge chips (16x area, 20 per wafer, 11 good) cost $454.55, about 35x.
- Example: a 100 mm^2 laptop processor costs more than 100 times a 1 mm^2 watch processor in the same process.

### Defect
A small faulty spot on a wafer, caused by impurities in the silicon or by an error in a processing step. A typical wafer has a handful, scattered roughly at random, and any chip that contains one fails testing.
- A defect kills only the chip it lands on, so with large chips each defect removes a larger share of the wafer and yield falls.
- With few large chips, two defects may hit the same chip, so fewer chips are lost than there are defects.

### Die
An individual chip cut from a processed wafer, before packaging.

### Dynamic power
Power consumed by activity in the circuit, that is, by transistors switching from one state to another. Also called active power.
- Formula: P = 1/2 * C * V^2 * f * alpha (C capacitance, V supply voltage, f clock frequency, alpha activity factor)
- Supply voltage is the strongest lever because it enters squared: a 10% voltage cut saves about 19% of dynamic power, while a 10% frequency increase costs only 10%.
- Example: after a shrink, V = 0.9x and f = 1.1x give P_new / P_old = 0.9^2 * 1.1 = 0.891, about 0.9.
- Example: a chip drawing 30 W at 1.0 V and 2 GHz draws 30 x 0.81 x 0.9 = 21.9 W at 0.9 V and 1.8 GHz, and 30 x 2.25 x 1.5 = 101.3 W at 1.5 V and 3 GHz.
- Contrast: Static power, consumed while the chip is powered but idle.
- (L18) The switching power of a chip, roughly proportional to frequency times voltage squared.
  - Formula: `P ~ f x V^2`; since a higher frequency needs proportionally higher voltage, `P ~ f^3`.
  - Example: a 10% higher clock costs 1.1^3 = 1.331, about 33% more power. Conversely, `f_new = (P_new / P_old)^(1/3) x f_old`, so 100 W instead of 75 W buys only about 10% more clock.
  - This is why faster single cores stopped being practical.
- (L22) The power a core spends switching, which sets how fast a core can run within its share of a power budget.
  - Formula: P = c x V^2 x f, where c is a constant (capacitance and activity), V the supply voltage and f the clock frequency.
  - With V roughly proportional to f, P is proportional to f^3.
  - Difference: L01 writes the formula with the factor 1/2 and alpha and treats V and f as separate levers; L18 and L22 fold the constants away and let V track f, which gives P proportional to f^3.
- Also in: L18, L22.

### Fabrication yield
The fraction of chips on a wafer that pass testing. For the same wafer size and defect count, smaller chips give a higher yield.
- Formula: yield = working chips / chips on wafer
- Only complete, defect-free chips count as working; partial chips along the wafer edge do not.

### Leakage current
Current that flows through a transistor while it is nominally off. Lowering the supply voltage lets more current leak, which raises static power.
- In the faucet analogy, the supply voltage is the pressure holding the valve shut; with less pressure the valve closes only partially and drips.
- Modern transistors leak through several paths, not only the main one, so static power is the sum of many leakage mechanisms.
- (L15) The small current that flows through a transistor even when it is off. In DRAM it slowly drains the cell capacitor until a stored 1 can no longer be told apart from a 0.
  - In SRAM leakage does not matter, because the powered inverters keep restoring the value.
  - Difference: L01 counts leakage as the source of static power; L15 counts it as what makes a DRAM cell lose its value.
- Also in: L15.

### Memory capacity
The amount of data a memory module of a given size holds, in gigabytes. It roughly doubles every two years, following Moore's Law.
- Contrast: Memory latency, which improves only about 1.1x per two years.

### Memory latency
The time to complete one memory operation. It improves only about 1.1x every two years, far slower than processor speed.
- Contrast: Memory capacity, which doubles every two years.
- (L15) The time the last-level cache sees for a miss: the request over the front-side bus, the controller working out what to do, the page open, read and column address sent to the right DRAM module, the data moving back over the memory channel (a whole cache line, so the transfer takes a while), and the processor chip assembling the line and filling L3. The DRAM access itself is only part of it.
  - The controller reads the data at the channel's bus frequency and sends it to the processor over the front-side bus at a different data rate.
  - Difference: L01 tracks memory latency as a technology trend; L15 breaks the latency of one miss into the parts of its path.
- Also in: L15.

### Memory wall
The widening gap between processor speed, which roughly doubles every two years, and memory latency, which improves only about 1.1x in the same period. The gap compounds each period. It is a side effect of Moore's Law, which helps processors and memory capacity but does little for access time.
- Example: over 10 years (five periods), processor speed grows 2^5 = 32x and latency improves 1.1^5 = 1.61x, so the processor is about 19.9 times faster relative to memory.
- Caches are the main way processors cope with it.

### Moore's Law
The observed trend that every 18 to 24 months twice as many transistors fit on the same chip area. It is a statement about manufacturing, not a physical law, and its rate is a planning assumption that may not hold.
- Architects translate each doubling period into targets: 2x processor speed, 0.5x energy per operation for the same work, 2x memory capacity.
- Two ways to spend it: a smaller chip with the same performance at lower cost (phones, watches), or the same area with more performance at the same cost (high-performance processors).
- Example: had train speed doubled every two years from 1971 to 2007 (18 doublings, factor 2^18 = 262,144), a 380 km/h train would reach 99,614,720 km/h, about 1,600 times Voyager-1.
- (L18) The number of transistors at the same cost and chip area doubles about every 18 months.
  - With width and clock no longer paying off, the extra transistors go into more cores, which doubles performance only if software uses all the cores.
  - Difference: L18 gives the period as about 18 months; L01 gives 18 to 24 months.
- Also in: L18.

### Optimal voltage
The supply voltage that minimizes total power. Above it dynamic power dominates; below it static (leakage) power dominates, so total power plotted against voltage is a valley with the optimum at the bottom.
- Modern processors already run near the point where static power becomes a problem, so further voltage cuts no longer buy power savings.

### Package
The casing a chip is placed in after the wafer is cut, with the connection pins that attach it to a board. Each packaged chip is then tested; chips that pass are sold and the rest are discarded.

### Processor speed
Processor performance in the narrow sense: how many instructions the processor completes per second (IPS). It roughly doubles every two years under Moore's Law.
- Speed is one of three goals an architect weighs, with cost and power.

### Speed, cost and power tradeoff
The balance an architect strikes between processor speed, fabrication cost and power consumption. Lower cost lets a processor go into cheaper devices such as refrigerators and watches; lower power means smaller bills, longer battery life and smaller form factors. Improvement does not always mean faster; the right mix depends on the kind of computer.
- Example: option A (2x speed, 1x cost, 1x power) might suit a desktop; option B (1.1x speed, 0.5x cost, 0.5x power) might suit a phone or embedded device.
- Example: among six laptop processors from Crawlium to Burnium (Crawlium, Slowium, Laptium, Fastium, Hotium, Burnium), the fastest, Burnium, is the worst, because its speed costs too much battery life, weight and price; the middle designs beat both extremes, so the lecture eliminates them first.

### Static power
Power a chip draws while powered on but idle, doing no useful switching. It comes from leakage current, which rises as the supply voltage falls, and it is why voltage cannot be lowered indefinitely to save power.
- Contrast: Dynamic power, consumed by transistor switching, which falls as voltage falls.

### Supply voltage (V)
The power supply voltage of the chip. It enters the active power formula squared, so it has the largest effect on dynamic power, but lowering it raises leakage and static power.
- Smaller transistors can hold the old speed at a lower voltage, but a large frequency increase requires keeping voltage at its old level or raising it.

### Technology trends
Expected changes in technology, and the parts expected to be available when a design is finished. Because design takes long and technology improves quickly, a computer built from parts available when design starts is obsolete at completion; the architect instead designs for the technology anticipated at completion.
- Moore's Law is the best-known such trend.

### Total power
The sum of static and dynamic power. The two terms move in opposite directions as supply voltage changes, so total power has a minimum at an intermediate voltage.
- Formula: P_total = P_static + P_dynamic

### Wafer
A thin disc of silicon, about 12 inches (30 cm) across, on which chips are fabricated. Each processing step prints one layer of circuitry on every chip at once, and the wafer is then cut into chips. Processing a wafer costs roughly the same, thousands of dollars, whatever is printed on it.
- Example: a 30 cm leading-edge wafer cost $5000 to $6000 in 2001 (Patterson and Hennessy).

### Wafer edge loss
The partial chips along the round edge of a wafer, which are unusable. It grows with chip size, so chips per wafer fall faster than 1/area.
- Example: 4x the area of a small chip gives 96 chips per wafer, not 400 / 4 = 100; 16x gives 20, not 24.

## L02 Metrics and Evaluation

### Actual workload
The full set of programs a particular user runs, with their real inputs. It is the ideal thing to time when comparing machines, but it is impractical to use.
- Many different programs must be set up and run to measure it.
- One user's workload does not represent anyone else's.
- Faithful data on what a user runs, with what inputs, is hard to collect.
- Contrast: Benchmark, an agreed stand-in for real use that everyone can run identically.

### Amdahl's Law
A formula for the overall speedup of a program when an enhancement speeds up only part of its execution time. The denominator is the new execution time as a fraction of the old one; inverting it gives old time over new time.
- Formula: `overall speedup = 1 / ((1 - frac_enh) + frac_enh / speedup_enh)`
- The ceiling for any enhancement is `1 / (1 - frac_enh)`, reached as `speedup_enh` goes to infinity, and is set entirely by the untouched part.
- Example: 1.6x on 80% of time gives 1 / (0.2 + 0.5) = 1.43, while 20x on 10% gives only 1 / 0.905 = 1.105.
- Several parts with different speedups (including slowdowns) are handled by dividing each part's fraction by its own speedup and summing.
- (L18) The speedup from an improvement is limited by the fraction of execution that can use it.
  - Example: wider issue helps only code with enough independent instructions to fill the slots; long dependency chains gain nothing and cap the overall speedup, so going past 4-wide gives diminishing returns.
- Also in: L18.

### Application kernel
A benchmark made of only the most time-consuming part of a real application, usually a loop, isolated from the rest. It exercises the code that dominates run time but still needs enough of the system to compile and run it, so it suits testing once a prototype machine exists.
- Contrast: Synthetic benchmark, a purpose-written imitation of a kernel rather than real application code.

### Arithmetic mean
The sum of n values divided by n. It is a fair summary of the execution times of a single machine, but it must not be used to average ratios such as speedups.
- Example: speedups 2.0, 0.7 and 2.2 have arithmetic mean 1.63, while the speedup of the mean times (12 s / 8 s) is 1.5; the two routes disagree.
- Contrast: Geometric mean, which gives the same answer by both routes.

### Benchmark
A set of programs plus their input data that interested parties have agreed to use for performance measurement. The agreement, usually from an industry consortium, user groups, or both, is what makes numbers comparable across machines: everyone runs the same code on the same data.
- Four types, from most to least faithful: real applications, application kernels, synthetic benchmarks, peak performance.

### Benchmark standards organization
A body that collects input from manufacturers, user groups and academic experts and curates a standard benchmark suite, so that no single manufacturer writes the benchmarks. Its output includes instructions for taking representative measurements, which fix how a run is done so results from different machines can be compared.
- Example: TPC, EEMBC, SPEC.

### Benchmark suite
Several benchmark programs, each with its own input data, where each program stands in for one class of application. A suite keeps a machine from looking good by being fast at only one kind of work.
- Example: SPEC holds a compiler (gcc), a compression tool (bzip) and physics simulation (CactusADM), among others.

### Clock cycle time
The length of one clock cycle in seconds, the inverse of the clock frequency. It is the third factor of the Iron Law, set by processor design (less work per cycle allows a shorter cycle) and by circuit design and transistor physics.
- Formula: `seconds / cycle = 1 / clock frequency`
- Tradeoff: a shorter cycle usually means each instruction needs more cycles.

### CPU time
The time the processor spends running one program, also called processor time. The Iron Law splits it into instruction count, cycles per instruction and clock cycle time.
- Formula: `CPU time = (instructions / program) x (cycles / instruction) x (seconds / cycle)`

### Cycles per instruction (CPI)
The average number of clock cycles an instruction takes. It is the second factor of the Iron Law, set by the ISA (simpler instructions generally need fewer cycles) and by the processor design implementing it.
- With mixed instruction types, the average CPI is the sum of each type's CPI weighted by its share of instructions, or total cycles divided by total instruction count.
- Example: 40% at CPI 1, 20% at 4, 30% at 2, 10% at 3 gives CPI = 0.4 + 0.8 + 0.6 + 0.3 = 2.1.
- (L03) The average number of clock cycles the processor spends per completed instruction. In a pipeline that completes at most one instruction per cycle, the initial fill, stalls and flushes can only push it above 1.
  - Example: one stall cycle every 5 instructions gives CPI = 6 / 5 = 1.2, a 20% slowdown.
  - Example: the lecture's load followed by two dependent ADDs gives CPI = 5 cycles / 3 instructions = 1.67 over that window.
- (L04) The average number of cycles per instruction, used in L04 to measure the cost of mispredictions on top of an ideal CPI.
  - Formula: CPI = ideal CPI + (mispredictions / instruction) x (penalty / misprediction).
  - Formula: with a fraction b of branches and accuracy acc on them, mispredictions / instruction = (1 - acc) x b.
  - Example: not-taken predictor on a five-stage pipeline: 1 + 0.12 x 2 = 1.24.
  - Example: a 4-wide pipeline has ideal CPI 0.25; with penalty 10, CPI goes from 1.45 (88%) to 0.35 (99%), a 4.14 speedup.
- (L06) The number of clock cycles divided by the number of instructions executed. Values below 1 mean the processor completes more than one instruction per cycle on average.
  - Formula: CPI = cycles / instructions = 1 / IPC.
  - Example: if all N instructions enter a five-stage pipeline together, CPI = 5 / N, which tends to 0 as N grows; that limit is ideal only on paper because RAW dependencies prevent it.
- (L10) The average number of clock cycles each instruction costs; the inverse of IPC. Loop analyses in L10 report the steady-state CPI, cycles per iteration divided by instructions per iteration.
  - Example: on the 4-issue in-order machine, the original array loop has CPI 3/5 = 0.6, scheduled 0.4, unrolled once 0.625, unrolled once and scheduled 0.375.
  - Contrast: Instructions per cycle (IPC), the same measure inverted.
- Also in: L03, L04, L06, L10.

### Diminishing returns
The consequence of Amdahl's Law that repeatedly speeding up the same part of a program buys less overall speedup each round. Each improvement shrinks that part's share of execution time, and the benefit scales with that share; later improvements also tend to cost more effort.
- Example: a phase at half the time sped up 2x per generation gives 1.33, then 1.2, then 1.11, approaching 1.
- `frac_enh` for each generation must be measured against the previous generation's execution time.
- Remedy: reassess each generation which component now dominates execution time.

### Embedded Microprocessor Benchmark Consortium (EEMBC)
A benchmark standards organization, pronounced "embassy", whose suites target embedded processing, such as processors in cars, video players, printers and phones.

### Enhanced fraction (frac_enh)
In Amdahl's Law, the fraction of the original execution time affected by an enhancement. It must be a share of time, not of instructions, cycles or lines of code; a share given in another quantity must first be converted to execution time.
- Example: branches that are 20% of instructions at CPI 4, with average CPI 2.1, are 0.8 / 2.1 = 38.1% of execution time. Using 0.2 instead of 0.381 gives a wrong speedup of 1.111 rather than 1.235.

### Generalized Iron Law
The Iron Law for programs whose instruction types take different numbers of cycles: count cycles per type, sum them, then convert to seconds. The basic Iron Law is the special case where every type has the same CPI.
- Formula: `CPU time = (sum over types i of IC_i x CPI_i) x (time per cycle)`
- Example: 10B branches at 4, 15B loads at 2, 5B stores at 3 and 20B adds at 1 give 105 x 10^9 cycles; at 4 GHz that is 26.25 s.

### Geometric mean
The nth root of the product of n values. It is the correct way to summarize ratios such as speedups, because the product of ratios equals the ratio of products: the geometric mean of the speedups equals the speedup of the geometric means.
- Formula: `geometric mean = (a_1 x a_2 x ... x a_n)^(1/n)`
- Example: speedups 2 and 8 give (2 x 8)^(1/2) = 4, not the arithmetic mean 5.
- Contrast: Arithmetic mean, acceptable only for one machine's execution times.

### Instruction count (IC)
The number of instructions a program executes. It is the first factor of the Iron Law, set by the algorithm and compiler (doing the same work with fewer instructions) and by the ISA (simpler instructions mean more of them are needed). `IC_i` denotes the count for instruction type i.

### Instruction set architecture (ISA)
The instruction set a processor implements. In the Iron Law it affects both instruction count and CPI, and it is one of the two levers, with processor design, that computer architecture mainly works on.
- Tradeoff: a complex ISA needs fewer instructions, each taking more cycles; a simple ISA needs more instructions, each taking fewer cycles.

### Iron Law of Performance
The decomposition of CPU time into three factors: instructions per program, cycles per instruction and seconds per cycle. Each factor is controlled by different design decisions, but they trade off against each other, so a good design minimizes the product rather than any single factor.
- Formula: `CPU time = (instructions / program) x (cycles / instruction) x (seconds / cycle)`
- The units cancel to seconds per program.
- Example: 3 x 10^9 instructions at CPI 2 on a 3 GHz clock take 6 x 10^9 / (3 x 10^9) = 2 s.
- (L03) The relation that gives a program's execution time as the product of its instruction count, CPI and cycle time.
  - Formula: execution time = number of instructions x CPI x cycle time.
  - For a fixed program, the choice of pipeline depth trades CPI against cycle time.
- (L10) The equation that splits CPU execution time into three factors, used to judge compiler optimizations. Clock cycle time is a property of the processor; compiler techniques work on the instruction count and CPI.
  - Formula: CPU execution time = (number of instructions) x (CPI) x (clock cycle time).
  - Example: unrolling the array loop once raises CPI from 0.6 to 0.625 but cuts the instruction count from 5000 to 4000, so total cycles fall from 3000 to 2500.
- Also in: L03, L10.

### Latency
The time from the start of one task to its completion. Performance is proportional to 1 / latency; for a whole program, latency is its execution time.
- Contrast: Throughput, tasks per unit time; in general throughput is not 1 / latency.
- (L03) The time for one unit of work, such as one instruction, to go from start to finish. Pipelining does not reduce it.
  - Example: an instruction taking 20 ns through five equal stages still takes 5 x 4 ns = 20 ns when pipelined.
  - Contrast: throughput, the rate at which units complete, which pipelining raises.
- Also in: L03.

### Lhadma's Law
The corollary to Amdahl's Law (Amdahl spelled backwards): while making the common case fast, do not slow the uncommon case down too much. A small fraction with a large slowdown can dominate the new execution time.
- Example: 90% of time sped up 2x and 10% slowed 10x gives 1 / (0.45 + 1.0) = 0.69, a net slowdown.
- Even an infinitely fast common case caps the speedup at 1 / 1.0 = 1 in that example.

### Make the common case fast
The design rule drawn from Amdahl's Law: spend effort on the component that occupies the largest share of execution time, because that share caps any improvement. A small gain on a large fraction beats a large gain on a small fraction.
- Example: raising a clock from 2 to 2.3 GHz (1.15x on 100% of time) beats cutting branch CPI 4 to 3 on 20% of time (1.05) and store CPI 3 to 2 on 10% of time (1.034).

### Peak performance
The theoretical maximum rate of instructions per second a machine could reach under ideal conditions. No code is run to obtain it, so it describes ideal rather than typical behavior and is mainly a marketing number.

### Performance
How good a machine is at running work, measured either by latency or by throughput.
- Formula: `performance proportional to throughput`, and `performance proportional to 1 / latency` (that is, 1 / execution time).

### Pipelining
Overlapping work on several tasks by splitting each into stages, so a new task can enter a stage as soon as the previous one leaves it. It is the usual reason throughput exceeds 1 / latency.
- Example: a car assembly line of about 20 equal steps has latency 4 h but, once full, finishes one car every 4 h / 20 = 12 min, which is 5 cars/h rather than 0.25 cars/h.
- (L03) Splitting work into stages so the next unit enters a stage as soon as the current one leaves it, instead of waiting for the current unit to finish completely. It leaves latency unchanged and raises throughput.
  - Example: oil carried by bucket repeats the whole 3-day trip per load; a pipe also takes 3 days to deliver the first oil, then delivers continuously.
  - Ideal speedup in throughput equals the number of stages, when stages are balanced and nothing stalls.
- Also in: L03.

### Real application benchmark
A benchmark that runs a whole application. It is the most representative of actual use and the hardest to set up, sometimes impossible on a new machine that lacks an operating system, full hardware or GPUs.

### Slowdown
A speedup below 1: longer execution time or lower throughput than the reference machine.
- Example: the old laptop relative to the new one in the video-compression quiz has speedup 10 / 240 = 0.04.
- A speedup below 1 for a machine that is plainly faster means the ratio was taken the wrong way round.

### Speedup
The number N in "X is N times faster than Y", the ratio of X's speed to Y's. Above 1 means X performs better; below 1 means worse.
- Formula: by throughput, `N = throughput(X) / throughput(Y)`; by latency, `N = latency(Y) / latency(X)`, with the slower machine's latency on top.
- Example: 4 hours (240 min) on the old laptop and 10 min on the new gives 240 / 10 = 24.
- The speedups of X over Y and Y over X are reciprocals.

### Standard Performance Evaluation Corporation (SPEC)
A benchmark standards organization whose suite targets engineering workstations and raw processors, with mostly processor-bound rather than I/O-intensive workloads. It tries to cover the range of uses a high-performance processor might see.
- Example workloads: gcc (compiler), bwaves and lbm (fluid dynamics), Perl (string processing), CactusADM (physics), xalancbmk (XML parsing), calculix and dealII (differential equations), bzip (compression), go and sjeng (game AI).

### Synthetic benchmark
A small purpose-written program that imitates the behavior of an application kernel. It is much simpler to compile, so it runs on early prototypes and suits design studies, but because it is not real code it says little to a general audience.
- Contrast: Application kernel, which is actual code cut from a real application.

### Throughput
The number of tasks completed per unit time, such as operations per second. Performance is proportional to throughput. Pipelining or parallel copies can raise it without changing latency.
- Example: 2 servers each taking 1 ms per order give 2000 orders/s with latency still 1 ms.
- Contrast: Latency, the time for one task.
- (L03) The number of units of work completed per unit of time. Pipelining raises it by overlapping units in different stages.
  - Example: a 20 ns instruction split into five 4 ns stages completes one instruction every 4 ns once full: 0.25 instructions per ns, against 0.05 unpipelined.
  - Contrast: latency, the time for one unit, which pipelining does not reduce.
- Also in: L03.

### Transaction Processing Performance Council (TPC)
A benchmark standards organization whose suites cover databases, web servers, data mining and other transaction processing.

## L03 Pipelining

### Arithmetic logic unit (ALU)
The datapath component that performs the operation an instruction specifies, such as `ADD`, `SUB` or `XOR`. For loads and stores it computes the memory address.
- Example: in the five-stage pipeline it is stage 3 (A), where branches and jumps are also resolved.

### Branch penalty
The number of bubbles a taken branch or jump costs, because the instructions fetched behind it came from the wrong path and must be flushed. It equals the number of stages before the stage that resolves the branch.
- Formula: bubbles per taken branch = (stage that resolves the branch) - 1.
- Formula: CPI = 1 + (fraction of instructions that are branches) x (fraction taken) x (bubbles per taken branch).
- Example: 20% branches, 50% taken, resolved in stage 3: CPI = 1 + 0.20 x 0.50 x 2 = 1.2.
- Example: 10-stage pipeline, 25% taken branches, resolved in stage 6: CPI = 1 + 0.25 x 5 = 2.25.
- The penalty grows with pipeline depth, since deeper pipelines usually resolve branches later.

### Branch prediction
A technique that guesses a branch's outcome and target so the fetch stage usually fetches the correct instructions before the branch resolves. It reduces or nearly removes the branch penalty; the course covers it in later lessons.
- (L05) A response to a control hazard that guesses the branch direction and fetches down the guessed path. A correct guess costs nothing; a wrong guess flushes every instruction fetched after the branch.
  - Contrast: predication makes no guess and always executes both paths, so it never mispredicts but always wastes the losing path's work.
  - Prediction wins for loops, calls and returns, and large if-then-else blocks.
- Also in: L05.

### Bubble
An empty pipeline slot in which no useful work is done. It is created when an instruction stalls (nothing moves into the stage ahead of it) or when an instruction is flushed, and it travels down the pipeline one stage per cycle.
- Each bubble is a cycle in which nothing completes at the end of the pipeline, so bubbles push CPI above 1.

### Control dependency
The relation between a branch and the instructions whose execution depends on its outcome. Every instruction after a branch in execution order, on both the fall-through path and the target path, is control dependent on it.
- Example: after `BEQ R1, R3, Label`, the fall-through instructions run only if the branch is not taken, and the instructions at `Label` run only if it is.
- Contrast: data dependency, which concerns values passed between instructions rather than which instructions execute.
- (L04) As control dependence: the dependence of the next instruction to fetch on an outcome the pipeline does not know yet, created by branches and jumps.
  - Contrast: control hazard, the pipeline cost that the dependence causes.
- (L06) A dependency that exists because instructions after a branch should run only if the branch goes their way. It concerns which instructions run, not values passed between registers.
  - ILP ignores control dependencies by assuming perfect same-cycle branch prediction, so code at a branch target can run before the branch itself executes.
  - Example: a taken `BNE` resolves in cycle 3, but an independent instruction at `Label` runs in cycle 1 on the ideal processor.
- (L07) A dependency in which which instruction comes next depends on the outcome of a branch. Branch prediction removes most of its cost by fetching past the branch before it resolves.
- Also in: L04, L06, L07.

### Control hazard
A control dependency that causes incorrect execution in a given pipeline: the fetch stage has fetched instructions from the wrong path before a branch or jump resolved.
- Remedy: flush the wrong-path instructions and fetch from the correct target. Stalling and forwarding do not apply, since the instructions are wrong rather than early.
- (L04) The pipeline stall or wasted work caused by a control dependence: the fetch stage must choose the next instruction before the branch resolves. Branches and jumps are common, so flushing the pipeline on each one performs poorly.
  - Example: in a five-stage pipeline that resolves branches at the end of the ALU stage, a mispredicted branch costs 3 cycles, a 2-cycle penalty.
  - Difference: L03 defines the hazard as the incorrect execution a control dependency causes; L04 defines it as the stall or wasted work that results.
- (L05) The problem that the processor must keep fetching instructions before it knows which way a branch goes. The two broad responses are branch prediction and predication.
- Also in: L04, L05.

### Cycles per instruction (CPI) (L03)
See Cycles per instruction (CPI) (L02).

### Data dependency
A relation in which one instruction produces or uses a value that another instruction also produces or uses through the same register. It is a property of the program alone.
- Kinds: read after write (RAW), write after write (WAW) and write after read (WAR).
- Contrast: control dependency, which concerns which instructions execute.

### Data hazard
A data dependency that causes incorrect execution in a given pipeline, typically an instruction reading a register before the producing instruction has written the new value.
- Remedy: stall the dependent instruction, forward the value to it, or both. Flushing does not apply.
- In the five-stage pipeline only RAW dependencies can become hazards.

### Data memory (DMEM)
The datapath component that loads read from and stores write to, accessed in the MEM stage. The address comes from the ALU.

### False dependency
A write after write (WAW) or write after read (WAR) dependency, in which the instructions pass no value to each other and conflict only because they use the same register name. Also called a name dependency.
- Contrast: read after write (RAW), a true dependency, where the consumer needs the value the producer creates.
- (L06) A WAR (anti) or WAW (output) dependency, also called a name dependency. The instructions conflict only because the program reuses the same register name for different results; no data flows between them.
  - Writing the later result to an unused register removes the dependency, which is what register renaming does.
  - Contrast: true dependency (RAW), where data really flows from producer to consumer and the only remedy is to wait.
- (L07) A dependency that exists only because two instructions reuse the same register name, with no value passed between them. Write-after-read (WAR) and write-after-write (WAW) are false dependencies, also called name dependencies. Register renaming removes them.
  - Contrast: Read-after-write (RAW) dependency, a true dependency that renaming cannot remove.
- (L09) As false register dependency: a write-after-read (WAR) or write-after-write (WAW) name dependency between instructions through a register. Register renaming removes it.
  - Contrast: True register dependency, a read-after-write (RAW) dependency, which renaming cannot remove and scheduling must obey.
- (L10) As false dependence: a dependence that comes from reusing a register name rather than from data flow: a write-after-read or write-after-write hazard. Register renaming, in hardware or by the compiler, removes it.
  - Example: in the scheduling quiz, the second load-add-store group reuses R1, so it cannot move up until the compiler renames it to R10.
  - Contrast: Read-after-write (RAW) dependence, a true dependence that renaming cannot remove.
- Also in: L06, L07, L09, L10.

### Five-stage pipeline
The simple processor pipeline used in the lesson, with one cycle per stage: FETCH (F), READ/DECODE (D), ALU (A), MEM (M) and WRITE (W). An instruction reads its source registers in D and writes its destination register in W.
- F: read the instruction from instruction memory at the PC.
- D: decode the instruction and read its registers.
- A: compute the result or the memory address; branches resolve here.
- M: access data memory (loads and stores only).
- W: write the result into a register.

### Flush
Removing instructions that should never have entered the pipeline and replacing them with bubbles. It is the corrective action for control hazards, used when a branch or jump resolves to a target other than the one fetch followed.
- The number of flushed instructions equals the number of stages before the stage that resolves the target: two in the five-stage pipeline.
- Contrast: stall, which holds correct instructions in place instead of discarding them.
- (L08) Discarding uncommitted entries from the ROB, along with wrong-path work in the RSes and execution units, so their results never reach architectural state. Used on branch mispredictions (everything younger than the branch) and exceptions (the faulting instruction and everything younger).
  - Example: flushed instructions end up as if never fetched; their Done results lived only in the ROB, so nothing visible is lost.
- Also in: L08.

### Forwarding
Passing a result directly from a later pipeline stage to the stage where a dependent instruction uses it, replacing the stale operand that instruction read from the register file. It uses the fact that a result usually exists inside the pipeline before it is written back.
- Example: `ADD R1, R2, R3` then `SUB R4, R1, R5`: ADD's result leaves A at the end of one cycle and is forwarded to SUB as it starts A the next, so no cycle is lost.
- Limit: the value must already exist when the consumer needs it. Forwarding cannot send a value backward in time.
- Preferred over a stall when it works, because it costs no cycle.
- (L06) Passing a result from the producing instruction directly to a consuming instruction before the result is written to the register file. A dependent instruction can use the value in its own execute stage in the cycle after the producer's execute stage. That holds for an arithmetic result, which is produced at the end of E; a load result is produced at the end of M, so a dependent instruction waits one cycle longer.
  - Forwarding cannot help two instructions executing in the same cycle: the producer's result is ready only at the end of the cycle, and the consumer needs it at the start.
  - Example: I1 `R1 = R2 + R3` and I2 `R4 = R1 - R5` cannot execute together; I2 stalls one cycle and then receives R1 by forwarding.
- Also in: L06.

### Hazard
A dependency that produces incorrect execution in a particular pipeline. It depends on both the program, which supplies the dependency, and the pipeline, which determines when each instruction reads and writes.
- Handling: detect the hazard, then flush, stall or forward.
- Example: in the five-stage pipeline a RAW dependency is safe when three or more instructions separate producer and consumer, or two if the register file writes before it reads within a cycle.
- Example: in a three-stage pipeline that reads in S2 and writes in S3, only the instruction immediately after the producer can be a hazard.
- Contrast: data dependency, which is a property of the program alone.

### Ideal CPI
The CPI a pipeline design achieves when it is full and nothing stalls or flushes. It is 1 for a pipeline that completes one instruction per cycle; processors that complete several instructions per cycle have an ideal CPI below 1.

### Initial fill
The cycles the first instruction needs to pass through every stage before any instruction completes. Only the first instruction pays the full pipeline latency; each later one adds a single stage time.
- Formula: pipelined time = k x t + (n - 1) x t for n jobs, k stages and t time per stage; unpipelined time = n x k x t.
- Example: 10 instructions in a 5-stage pipeline take 5 + 9 = 14 cycles (50 unpipelined), CPI 1.4.
- Example: 10 loads of laundry through three 1-hour devices take 12 hours pipelined, 30 unpipelined.
- Its CPI cost, (N + 4) / N in a 5-stage pipeline, approaches 1 as the instruction count grows.

### Instruction memory (IMEM)
The datapath component that supplies the instruction stored at the address in the program counter, read in the FETCH stage.

### Iron Law of Performance (L03)
See Iron Law of Performance (L02).

### Latency (L03)
See Latency (L02).

### Load-use penalty
The bubble that results when an instruction immediately uses the value a load brings from memory. The loaded value exists only at the end of the load's MEM stage, one cycle after the consumer needs it in the ALU stage, so the consumer must stall one cycle even with forwarding.
- Example: `LW R1, 0(R1)` followed by `ADD R1, R1, R1` needs a stall and then forwarding from the latch after M.
- Without forwarding the consumer waits for write-back: two bubbles in the lecture's five-stage example.

### Pipeline depth
The number of stages in a pipeline. More stages shorten the cycle time but raise CPI, because more instructions are in flight to be caught by hazards and branches resolve later.
- Performance alone favors about 30 to 40 stages for modern processors; beyond that, hazards dominate and execution time rises again.
- Power rises quickly with depth, because more cycles per second drive more pipeline latches. Counting power, modern processors use about 10 to 15 stages.

### Pipeline latch
A register between two pipeline stages that holds the intermediate results one stage passes to the next. Each latch spends energy every cycle, which is why power rises with pipeline depth.
- Forwarded values are taken from these latches, for example the latch after the ALU stage or after the MEM stage.

### Pipelining (L03)
See Pipelining (L02).

### Program counter (PC)
The register that holds the address of the next instruction to fetch from instruction memory.
- (L09) The address an instruction was fetched from. The lesson's LSQ example records it as a bookkeeping column.
- Also in: L09.

### Read after read (RAR)
Two instructions that read the same register without either writing it. It is not a dependency, because the register's value does not change between the reads, so the instructions can be reordered freely.
- Example: `ADD R1, R3, R4` and `ADD R2, R3, R7` both read R3.

### Read after write (RAW)
A data dependency in which an instruction reads a register that an earlier instruction writes; the read must see the value the write produced. Also called a flow dependency or true dependency, since the value does not exist until the producer creates it and no reordering removes the dependency.
- Example: `ADD R1, R2, R3` then `SUB R7, R1, R8`.
- The only kind of dependency that can become a hazard in the five-stage pipeline.
- Contrast: write after read (WAR), the same pair of accesses in the reverse order.
- (L06) As read-after-write (RAW) dependency: a dependency in which a later instruction reads a register that an earlier instruction writes. The reader must wait until the value has been produced.
  - It is the true dependency; renaming cannot remove it.
  - On the ideal processor, RAW dependencies alone set the CPI floor, between 0 and 1.
  - Example: I1 `R1 = R2 + R3`, I2 `R4 = R1 - R5`.
- (L06) As true dependency: a RAW dependency, where data really flows from the producing instruction to the consuming one as part of the program's meaning. It cannot be removed, only waited out.
  - It is the only dependency the ideal processor obeys, so it alone determines ILP.
  - Contrast: false (name) dependency, WAR or WAW, which renaming removes.
- (L07) A true dependency: an instruction needs a value that an earlier instruction produces. It cannot be removed, only waited on; out-of-order execution hides its cost.
  - Contrast: False dependency (WAR, WAW), which renaming removes.
- (L09) As true register dependency: a read-after-write (RAW) dependency in which one instruction produces a register value that a later instruction consumes. Tomasulo-like scheduling obeys it.
  - Contrast: False register dependency (WAR, WAW), which renaming removes.
- (L10) As read-after-write (RAW) dependence: a true dependence: an instruction reads a register that an earlier instruction writes, so it cannot start until that result is ready. Renaming does not remove it; only regrouping the computation, as in tree height reduction, can shorten such chains.
  - Example: `ADD R1, R1, R3` right after `LW R1, 0(R2)` must wait for the load.
  - Contrast: False dependence (WAR or WAW), which comes from register reuse.
- Also in: L06, L07, L09, L10.

### Register file (REGS)
The datapath component that holds instruction operands and receives results. Instructions read it in the decode stage and write it in the write stage.
- (L07) As floating-point register file (REGS): the architectural register file in Tomasulo's datapath. At issue, an operand whose RAT entry is blank is copied from REGS into the reservation station. At write result, REGS is updated only if the RAT entry for the destination still holds the broadcasting RS's tag.
- (L08) As architectural register file (ARF): the register file that holds committed, program-visible register values. The lecture figures label it REGS; the worked examples call it the ARF. With a ROB it is written only at commit, in program order.
  - Example: an empty RAT entry means "read the ARF".
  - Contrast: ROB VAL field, which holds results that are computed but not yet committed.
- Also in: L07, L08.

### Register write-before-read
A register file design in which a write happens in the first half of a cycle and a read in the second half, so an instruction reading a register in D gets the value written by an instruction in W during the same cycle.
- Effect in the five-stage pipeline: two instructions between producer and consumer suffice to avoid a RAW hazard, instead of three.

### Stall
Holding an instruction in its stage for one or more cycles because it cannot proceed correctly, typically because it needs a value not yet produced. The stage behind it cannot advance and the stage ahead receives a bubble.
- Example: a car whose front wheels are damaged stays in the front-wheel stage, the green car behind it waits, and the rear-wheel worker sits idle for a cycle.
- Example: an ADD that needs R1 from the LW just ahead of it waits in D for two cycles until LW writes R1 in W.
- A corrective action for data hazards, alone or combined with forwarding.
- Contrast: flush, which discards wrong instructions instead of holding correct ones.
- (L06) Holding an instruction back for one or more cycles so a hazard does not produce a wrong result.
  - Example: an instruction with a RAW dependency on one executing in the same cycle stalls one cycle; a later writer of the same register can be stalled before write-back so the WAW order is kept.
- (L10) A cycle in which an in-order processor issues nothing because the next instruction is waiting for an operand. Instruction scheduling tries to fill these slots with independent instructions.
  - Example: the original array loop on the one-issue machine spends 5 of its 10 cycles per iteration in stalls.
- Also in: L06, L10.

### Throughput (L03)
See Throughput (L02).

### Write after read (WAR)
A data dependency in which an instruction writes a register that an earlier instruction reads; the read must happen before the write. Also called an anti dependency, since it is RAW with the order reversed. It is a false dependency.
- Example: `SUB R7, R1, R8` then `MUL R1, R5, R6`.
- Never a hazard in the five-stage pipeline, because reads happen in D, well before later instructions write in W.
- (L06) A dependency in which a later instruction writes a register that an earlier instruction reads. The later write must not happen before the earlier read has obtained the old value. Also called an anti-dependency.
  - It is a false (name) dependency; renaming removes it.
  - Example: I2 `SUB R4, R1, R5` reads R5 and I4 `MUL R5, R8, R9` writes it; after renaming I2 reads P5 and I4 writes P20.
- (L07) A false dependency: a later instruction writes a register (or memory location) that an earlier instruction reads. If reordered, the earlier reader sees the new value too early. Renaming removes it for registers.
  - Example: in the long example I5 reads F6 and I6 later writes F6; I5 captured 7.1 at issue, so I6's write of -12.1 does not affect it.
- (L10) As write-after-read (WAR) hazard: a false dependence in which a later instruction writes a register that an earlier instruction still has to read. Moving the writer above the reader would overwrite the value too soon.
  - Example: moving `LW R1, 0(R4)` above `ADD R1, R1, R3` and `SW R1, 0(R2)` would overwrite R1 before they read it.
  - Contrast: Write-after-write (WAW) hazard, which concerns the order of two writes.
- Also in: L06, L07, L10.

### Write after write (WAW)
A data dependency in which two instructions write the same register; the writes must happen in program order so later readers see the later value. Also called an output dependency. It is a false dependency.
- Example: `ADD R1, R2, R3` and a later `MUL R1, R5, R6`.
- Never a hazard in the five-stage pipeline, because every instruction writes in the same stage, one cycle behind its predecessor.
- (L06) A dependency in which two instructions write the same register; the register must end with the value of the later writer in program order. Also called an output dependency.
  - It is a false (name) dependency; renaming removes it.
  - RAW stalls cause WAW hazards: a delayed earlier writer can finish after an independent later writer and overwrite its value.
  - Example: if instruction 2 writes R4 in C8 after a RAW stall and instruction 5 writes R4 in C7, R4 ends with the wrong value unless instruction 5 is stalled until C9.
- (L07) A false dependency: two instructions write the same register (or memory location). If reordered, the older value ends up as the final one. Renaming removes it for registers, since the RAT always points to the newest producer.
- (L10) As write-after-write (WAW) hazard: a false dependence in which two instructions write the same register, so reordering them would leave the wrong final value.
  - Example: in the tree height reduction quiz, I2' and I4' both write R11 in cycle 1; this is correct only with register renaming or a separate register such as R12.
  - Contrast: Write-after-read (WAR) hazard, in which a write must not overtake a read.
- Also in: L06, L07, L10.

## L04 Branches

### 1-bit history predictor
A direction predictor whose PC-indexed BHT entry holds one history bit H (the branch's last outcome) and two 2-bit counters, one used when H = 0 and one when H = 1. H selects the counter, the counter's upper bit is the prediction, the chosen counter is trained on the outcome, and H is overwritten with the outcome.
- Example: on `(TN)*` it predicts perfectly after two mispredictions; on `(NNT)*` it misses every T (100 of 300), because "last was N" covers both the first and the second N.
- Contrast: 2-bit history predictor, which separates NN from TN and predicts `(NNT)*` perfectly.

### 1-bit predictor
A BHT whose entries are a single bit: 0 predicts not taken (fetch PC + 4, the BTB is not read), 1 predicts taken (fetch the BTB target). It predicts whatever the branch did last time and is corrected when the branch resolves.
- Works well: branches that are always taken, always not taken, or heavily biased, and long loops.
- Works poorly: weakly biased branches and short loops; a single anomaly costs two mispredictions.
- Worst: taken and not-taken counts about equal; a strictly alternating branch (T N T N) mispredicts every time.
- Contrast: 2-bit counter, where one odd outcome does not flip the prediction.

### 2-bit counter (2BC)
A 2-bit saturating counter used as a BHT entry, also called the 2-bit predictor. The MSB is the prediction bit and the LSB is the hysteresis bit. States 00 (SN) and 01 (WN) predict not taken; 10 (WT) and 11 (ST) predict taken. Taken moves one step toward 11, not taken one step toward 00, clamping at the ends.
- Example: on T T T T N T T T starting at 11, the N moves it to 10, which still predicts taken: 1 misprediction, against 2 for the 1-bit predictor.
- From 00 it takes two taken outcomes in a row before it predicts taken.
- Worst-case sequence from 00: T T N T N ..., every prediction wrong.

### 2-bit history predictor
A direction predictor whose PC-indexed BHT entry holds 2 history bits (the branch's last two outcomes) and four 2-bit counters C0 to C3, one per history value. The history picks the counter, the counter predicts and is trained, and the outcome is shifted into the history.
- Formula: entry size = 2 + 4 x 2 = 10 bits.
- Example: `(NNT)*` uses C0, C1 and C2 and is predicted perfectly after warmup; C3 (history TT) is never touched.
- Example: `(NT)*` uses only C1 and C2.

### Anomaly
A single outcome that differs from a branch's usual behavior, such as one N in a run of T outcomes. A 1-bit predictor pays two mispredictions for it (the anomaly and the return to normal); a 2-bit counter in a strong state pays one.
- Example: T T T T N T T T gives 75% accuracy on a 1-bit predictor.

### Branch history table (BHT)
The table that predicts direction, whether the fetched instruction is a taken branch. It is indexed by the low bits of the PC, skipping the always-zero byte-offset bits, and is read on every fetch, since at fetch the processor does not know whether the instruction is a branch. Entries are small (1 bit, a 2-bit counter, or history plus counters), so the BHT can have many entries and few conflicts.
- Example: a 16-entry BHT uses PC bits 5:2; 0xC000 to 0xC01C map to entries 0 to 7.
- Contrast: BTB, which predicts the target and is read only when the BHT predicts taken.
- In shared-counter designs the lesson's sources use BHT for the counter table, while Yeh and Patt use it for the per-branch history table.

### Branch target buffer (BTB)
A PC-indexed table whose entries hold a predicted next PC (PC_NEW) for the current PC (PC_NOW). PC_NOW and the prediction travel with the instruction; when the branch resolves, a wrong prediction is overwritten with the actual next PC. It acts like a cache of recently used PCs, so it needs entries only for code that runs soon, and only for taken branches when paired with a BHT.
- Lookup must fit in one cycle, which keeps it small, while each entry holds a full target address (8 bytes with 64-bit addresses).
- Works for conditional branches, jumps and calls, whose target does not change; fails for returns from functions called from several sites.

### BTB index bits
The PC bits used directly as a BTB or BHT index, with no computation so that the lookup fits in one cycle. They come from the low end of the PC, because neighbouring instructions share their high bits, and they skip the bits that word alignment fixes at zero.
- Formula: a 2^k-entry table with 4-byte aligned instructions uses PC bits (k + 1)..2.
- Example: a 1024-entry BTB uses bits 11..2; PC 0x0000AB0C maps to entry 0x2C3 (707).
- Contrast: using bits 9..0 would give only multiples of 4, 256 of 1024 entries.

### Conditional branch
A branch that continues at a target only if a condition holds, such as `BEQ R1, R2, Label` (taken if R1 == R2). Its immediate field holds the offset from the next instruction's PC to the target.
- Formula: not taken, next PC = PC + 4; taken, next PC = PC + 4 + Imm.
- Needs a direction predictor; the BTB handles its target, since the label never changes.
- Contrast: unconditional jumps and calls, which are always taken.

### Control dependency (L04)
See Control dependency (L03).

### Control hazard (L04)
See Control hazard (L03).

### Correlated branches
Branches whose outcome depends on what other branches did recently, common because code after one test often depends on the same test. A global history captures the correlation.
- Example: `if (shape == "square")` followed later by `if (shape != "square")`; once the first outcome is in the global history, the second is predicted perfectly.
- Gshare suits them; pshare cannot see them.

### Counter initialization
The starting state of a 2-bit counter before its branch has run. A weak start (01 or 10) pays one misprediction if the first guess is wrong, a strong start pays two, but some start and some sequence always produce constant mispredictions.
- Example: from 01, T N T N is mispredicted 4 of 4 times; from 00 it is mispredicted 2 of 4.
- In practice designers usually start every counter at 00, the simplest reset state, since the cost is amortized for stable branches.

### Counter table
In a shared-counter predictor, the single table of 2-bit counters shared by all branches, indexed by the branch's history XOR PC index bits. Each entry is one 2BC, so a large counter table is cheap.
- The lesson's sources call it the branch history table (BHT); Yeh and Patt call it the pattern history table (PHT).
- Contrast: history table, which holds only history bits.

### Cycles per instruction (CPI) (L04)
See Cycles per instruction (CPI) (L02).

### Global history register
A single shift register into which the outcome of every branch is shifted, used by gshare in place of per-branch histories. Outcomes of unrelated branches are interleaved in it, so a self-similar branch needs more history bits than in pshare.
- Example: in the `i % 2` loop, the previous EVEN outcome sits three positions back, so gshare needs 3 bits where pshare needs 1.

### Gshare
A branch predictor with global history and shared counters: the PC is XORed with the global history register to index one shared table of 2-bit counters. It suits correlated branches.
- Contrast: pshare, which uses each branch's private history and suits self-similar branches, even-odd behavior and short loops.

### Hierarchical predictor
A predictor that combines one good, expensive predictor with one OK, cheap one. The cheap predictor handles the easy branches; the good one is updated, and allocates an entry, only for branches the cheap one predicts poorly. It usually beats a tournament predictor, because many branches are predicted well by a plain 2BC.
- Example: Pentium M uses a three-level hierarchy (2BC array, local-history, global-history).
- Contrast: tournament predictor, which pays for two good predictors on every branch.

### History table
In a shared-counter predictor, the table indexed by low PC bits whose entries hold only a branch's n history bits, no counters (an 11-bit history is an 11-bit entry).
- The lesson's sources call it the pattern history table (PHT); Yeh and Patt call it the branch history table (BHT).
- Contrast: counter table, which holds the shared 2-bit counters.

### History-based prediction
Predicting a branch from its recent outcomes as well as its PC: PC_next = f(PC_now, history(PC_now)). It records what just happened and learns what usually follows each history, which handles branches that switch direction in a fixed, repeating way.
- Example: `(NT)*` needs one outcome of history and `(NNT)*` needs two.
- Contrast: counters of any width, which can only follow the majority outcome.

### Hysteresis bit
The LSB of a 2-bit counter, also called the conviction bit. It records how sure the predictor is of the prediction bit, so one opposite outcome moves the counter from a strong to a weak state without changing the prediction.
- Contrast: prediction bit, the MSB.

### Meta-predictor
The PC-indexed array of 2-bit counters in a tournament predictor whose output selects which component predictor to trust for the branch. It trains on how the components did: no change when both are right or both wrong, toward gshare when only gshare is right, toward pshare when only pshare is right.

### Misprediction
A branch prediction that does not match the resolved outcome or target. The wrong-path instructions fetched after it are cancelled and fetch restarts at the correct PC.
- Example: a 2-bit counter that predicts taken for a branch that falls through.

### Misprediction penalty
The cycles lost on a misprediction, set by the pipeline stage where branches resolve. A wide pipeline also loses several instruction slots per cycle.
- Formula: a branch resolved in stage k costs k - 1 cycles.
- Example: five-stage pipeline resolving in stage 3, 2 cycles; Pentium 4 Prescott resolving in stage 31, 30 cycles.
- Example: a 4-wide pipeline with a 10-cycle penalty loses 4 x 10 = 40 instruction slots.
- (L05) The work discarded when a branch is mispredicted: roughly the number of instructions in flight between fetch and the stage where the branch resolves. It grows with pipeline depth and width.
  - Example: a 12-stage, 4-wide pipeline discards about 48 to 50 instructions.
  - The penalty counts instructions, not pipeline stages.
  - Difference: L04 measures the penalty in cycles lost; L05 measures it in instructions discarded.
- Also in: L05.

### Misprediction rate
The number of mispredictions per instruction, determined by predictor accuracy and by the fraction of instructions that are branches. Higher accuracy means a lower rate.
- Formula: (1 - accuracy) x branch fraction, if non-branches are never mispredicted.
- Example: 20% branches at 90% accuracy gives 0.1 x 0.2 = 0.02.

### N-bit history predictor
A history predictor whose BHT entry holds n history bits and 2^n 2-bit counters, one per history value. It predicts every repeating pattern of length up to n + 1 perfectly after warmup, but most counters stay idle: a pattern of length k touches at most k of them.
- Formula: cost per entry = n + 2 x 2^n bits.
- Example: with 1024 entries, n = 16 costs 134,234,112 bits, yet `(NT)*` still uses only 2 counters.
- Example: an 8-iteration loop branch has a length-9 pattern, so it needs n = 8, and uses 9 of 256 counters.

### Not-taken predictor
The simplest predictor: always fetch PC + instruction size, as if no instruction were a taken branch. It needs no table and no extra logic, and it is never worse than refusing to predict, so virtually every pipelined processor does at least this.
- Formula: with 20% branches and 60% of branches taken, correct = 80% + 40% x 20% = 88%; incorrect = 60% x 20% = 12%.
- Example: five-stage pipeline, CPI = 1 + 0.12 x 2 = 1.24.

### Pattern history table (PHT)
A table name used inconsistently. The lesson's sources use it for the per-branch history table of a shared-counter predictor; the standard literature (Yeh and Patt) uses it for the table of counters.
- Contrast: branch history table (BHT), whose meaning swaps the same way.

### PC-relative offset
The immediate field of a branch, holding the distance from the next instruction's PC to the target rather than the target address itself.
- Formula: taken target = PC + 4 + Imm, with 4-byte instructions.

### Pentium M predictor
A three-level hierarchical predictor: a large, cheap 2BC array, a tagged local-history predictor, and a tagged global-history predictor with a longer history. All three are looked up at once; a global tag match wins, then a local tag match, else the 2BC.
- Update: the 2BC is always trained, and the local and global entries are trained too wherever the branch is present, whether or not the prediction was right. Separately, a branch not in the local predictor that the 2BC mispredicts is inserted into the local predictor, and into the global one if the local predictor also does not predict it well.
- Mostly-taken branches stay in the 2BC array, so the local and global predictors need fewer entries.

### Perfect predictor
A predictor that always knows the next fetch address, so every instruction takes 1 cycle with no bubbles.
- Example: on a 3-instruction loop in a five-stage pipeline, it takes 3 cycles per iteration against 7 with no prediction, a 2.33 speedup.

### Predecoding
Decoding part of each instruction as it moves into the instruction cache and storing the result beside it, so fetch knows facts about the instruction before decode. It costs less power than decoding on every fetch and is more popular than predicting the same facts.
- Example: 32-bit instructions stored as 33 bits, the extra bit marking a `RET`.
- Other uses: a bit marking branches, so non-branches skip the predictors; the instruction length in variable-length instruction sets.

### Prediction bit
The MSB of a 2-bit counter (or the top bit of a wider counter): 0 predicts not taken, 1 predicts taken. It plays the role of the single bit of the 1-bit predictor.
- Contrast: hysteresis bit, the LSB.

### Pshare
A branch predictor with private history and shared counters: each branch keeps its own history in a PC-indexed history table, and the history XOR PC bits indexes one shared table of 2-bit counters. Simple patterns occupy few counters, leaving the rest for branches that need more.
- Example: always-taken uses 1 counter, `(NT)*` uses 2, `(NNNNT)*` uses 5, whatever the history length.
- Example: 11-bit index and 11-bit history cost 2^11 x 11 + 2^11 x 2 = 26,624 bits, against about 8 Mibit unshared.
- Collisions: different branches can share a counter; rare if the counter table is large relative to the history table.
- Contrast: gshare, which uses one global history and suits correlated branches.

### RAS overflow policy
What a full return address stack does on a call: do not push (keep old entries, drop new return addresses) or wrap around (overwrite the oldest entries). Wrap around is better, because deeper functions are smaller and called more often, so keeping the most recent return addresses makes the frequent inner returns hit.
- Either policy mispredicts sometimes; the real stack still holds the correct address, so recovery costs the usual penalty.

### Refusing to predict
Stalling fetch after an instruction until the next PC is certain. In the five-stage pipeline every non-branch costs 2 cycles, since it is known to be a non-branch only after decode, and every branch costs 3.
- Contrast: not-taken predictor, which costs 1 cycle for non-branches and is never worse.

### RET prediction
Predicting during fetch that the instruction at a PC is a `RET`, so the RAS is popped only for returns. One bit per PC, trained on whether the instruction there was a `RET` last time, is accurate.
- Popping on a non-return, such as an `ADD`, corrupts the stack and yields a wrong target.
- Contrast: predecoding, the more popular way to obtain the same fact.

### Return address stack (RAS)
A small hardware stack with a pointer, next to the other predictors, used only to predict the targets of function returns. A call pushes its return address (call PC + 4); a return pops the top entry as the predicted target. It must answer in one cycle, so it has few entries.
- Example: `CALL FUN` at 0x1230 pushes 0x1234, the `RET` pops it; `CALL FUN` at 0x1250 pushes 0x1254, the `RET` pops it. A BTB would predict 0x1234 both times.
- Contrast: the program's call stack in memory, which is unbounded and far from fetch.

### Saturating counter
A counter that increments on taken, decrements on not taken, and clamps at its minimum and maximum instead of wrapping. The 2-bit counter is one, clamped at 0 and 3, and its prediction is the top bit.

### Strong and weak states
The four states of a 2-bit counter: strong not-taken (SN, 00), weak not-taken (WN, 01), weak taken (WT, 10) and strong taken (ST, 11). From a strong state one opposite outcome only reaches the weak state on the same side; a real change of behavior walks through both weak states.

### Tag (predictor)
Upper PC bits stored beside a predictor entry to record which branch owns it. Several branches can map to the same entry, but only the one whose tag matches is predicted there; for the rest the predictor reports a miss.
- Example: the local and global predictors of the Pentium M.

### Taken branch
A branch whose outcome sends execution to its target rather than the next sequential instruction. For prediction, non-branches and not-taken branches lead to the same action (fetch the next instruction), so the predictor only needs to answer "taken branch or not" and, if taken, the target.
- Rule of thumb: about 20% of instructions are branches and about 60% of branches are taken.

### Tournament predictor
A predictor that runs two good component predictors side by side, usually gshare and pshare, and uses a PC-indexed meta-predictor to choose which one to trust for each branch. Both components train on every outcome.
- Example: with pshare and gshare covering complementary slices of the branches a 2BC misses, a hierarchical predictor puts a 2BC in front of a pshare/gshare tournament.
- Contrast: hierarchical predictor, which uses the expensive predictor only where the cheap one fails.

### Wider counters
Saturating counters of 3 or more bits per BHT entry, with the top bit as prediction. A 3-bit counter needs four opposite outcomes in a row to change from its strongest state. More bits add hysteresis, which helps only when anomalies arrive in streaks, and cost storage, so 2 bits remains the standard choice.
- Formula: a 3-bit counter is 1.5 times the size of a 2-bit one.
- Contrast: history-based prediction, which is what alternating branches need; a wider counter does nothing for them.

### Worst-case sequence
An outcome sequence on which a given predictor mispredicts every time. Every predictor has one; a good predictor makes it rare in real programs.
- Example: for a 2-bit counter starting at 00, T T N T N ..., which bounces between WN and WT.
- Example: for a 1-bit predictor, a strictly alternating T N T N.

### Wrong-path instruction
An instruction fetched after a branch on the path the branch did not take. On a misprediction it is cancelled before it completes. A wrong-path branch squashed before it resolves adds no penalty of its own.
- Example: two taken BNEs in a row under a not-taken predictor cost 2 cycles, the same as one, because the second BNE is flushed before it resolves.
- (L08) An instruction fetched and executed after a mispredicted branch, which should never have run. With a ROB its result stays in the ROB and is flushed when the mispredicted branch commits.
  - Example: after `BNE` predicted not taken but taken, the fall-through `ADD`, `MUL` and `DIV` are wrong-path.
- Also in: L08.

## L05 Predication

### Branch prediction (L05)
See Branch prediction (L03).

### Break-even accuracy
The branch prediction accuracy at which keeping the branch and if-converting it cost the same. Below it, if conversion wins; above it, keep the branch.
- Formula: branch work + m x penalty = predicated work, solved for the misprediction rate m; accuracy = 1 - m.
- Example: small if-then-else with 5 instructions per path and a 50-instruction penalty: m x 50 = 5, m = 0.10, accuracy 90%.
- Example: branch code averaging 2.5 instructions, converted code 4, penalty 30: 2.5 + 30 x m = 4, m = 0.05, accuracy 95%.
- Example: CPI 0.5, branch code 1.25 cycles, predicated code 1.5 cycles, penalty 10 cycles: m = 0.25 / 10 = 2.5%, accuracy 97.5%.

### CMOVcc
The x86 family of conditional moves, where `cc` is a condition code: `CMOVZ`, `CMOVNZ`, `CMOVG` (written `CMOVGT` in the lecture) and others. Each performs `if (cc) Dst = src;`.
- The condition comes from the flags set by an earlier compare or arithmetic instruction, so no register has to hold it; the opcode's `cc` picks the flag test.
- Contrast: MIPS `MOVZ`/`MOVN` read the condition from a general-purpose register operand.

### Conditional move
An instruction that writes its destination only when a condition holds, otherwise leaving it unchanged. It is the simplest hardware support for predication: one instruction, no branch, nothing to predict.
- Example: `MOV x, x1, cond` copies `x1` into `x` only if `cond` is true.
- Implementations: MIPS `MOVZ` and `MOVN`, x86 `CMOVcc`.
- Costs: needs compiler support, a separate opcode per condition, a scratch register per path result, and extra select instructions.
- Not fully backward compatible: only code compiled to use conditional moves benefits; old binaries keep their branches.

### Control hazard (L05)
See Control hazard (L03).

### Full predication
ISA support in which every instruction, not only a move, carries condition bits naming a predicate. The instruction executes but writes its destination only if its predicate is true; otherwise the write is dropped.
- Removes the two conditional-move overheads: no scratch registers (each instruction writes its real destination) and no select instructions (the predicate does the selecting).
- The remaining cost is the one all predication pays: executing both paths.
- Requires extensive ISA support: every instruction format reserves room for the condition field.
- Example: Itanium, where every instruction has a 6-bit qualifying predicate.
- Example: the `BEQZ` if-then-else becomes 3 instructions (`MP.EQZ` plus two guarded `ADDI`s), against 4 with conditional moves and an average of 2.5 for a perfectly predicted branch.

### Hard-to-predict branch
A branch that stays poorly predicted even with a sophisticated predictor. Such branches are the target of if conversion and can be found by profiling.

### If conversion
A compiler transformation that rewrites an if-then-else so that both the then path and the else path are computed unconditionally, followed by a step that selects which results to keep. The original branch disappears.
- Example: `if (cond) x = arr[i]; else x = arr[j];` becomes `x1 = arr[i]; x2 = arr[j]; x = cond ? x1 : x2;`.
- The converted code is longer but never mispredicts; it pays when the original branch would mispredict often.
- The select must not itself be a branch. If a branch is the only way to perform the select, the compiler does not if-convert.
- (L10) The predication technique applied by the compiler: the code of both sides of a branch is laid out as one branch-free sequence, each instruction guarded by a predicate, so wrong-path instructions still run but their results are discarded. Besides removing a branch that could be mispredicted, it merges small blocks into one large block, so the scheduler can move instructions across former block boundaries.
  - Limit: data dependences still fix the order, and a predicated instruction must stay below the instruction that sets its predicate.
  - Contrast: before if conversion, an instruction moved into one path of a branch runs only when that path is taken, so scheduling across the branch changes the program.
  - Not for loops: each iteration would need its own new predicate, and future iterations under predicates execute whether or not they are needed, so a loop that sometimes runs a million times and sometimes once would waste close to a million predicated-off iterations.
- (L11) Turning branches into predicated, straight-line code so the compiler can schedule across them.
  - Example: in a maze best-path search the compiler must if-convert many decisions, and many of the resulting operations are predicated out, so many VLIW slots do no useful work.
- Also in: L10, L11.

### In-flight instructions
The instructions fetched but not yet resolved at the point a branch resolves. Their count sets the misprediction penalty.
- Formula: in-flight instructions = stages x issue width; counting the whole pipeline gives an upper estimate.
- Example: 12 stages x 4 wide = 48, rounded to about 50.

### Large if-then-else
An if-then-else whose paths are long, where branch prediction beats predication. Predication always wastes the whole losing path, while a misprediction costs at most the penalty.
- Example: 100 instructions per path: predication wastes 100 every time; even an always-wrong prediction wastes only about 50.

### Misprediction penalty (L05)
See Misprediction penalty (L04).

### MOVN
MIPS move if not zero. `MOVN Rd, Rs, Rt` performs `if (Rt != 0) Rd = Rs;`, otherwise `Rd` is unchanged.
- Contrast: `MOVZ` tests the same register for zero; given the same `Rt`, exactly one of the two writes.
- Example: `MOVN R2, R4, R1` commits the then-path result to R2 only when R1 != 0.

### MOVZ
MIPS move if zero. `MOVZ Rd, Rs, Rt` performs `if (Rt == 0) Rd = Rs;`, otherwise `Rd` is unchanged.
- Example: `x = cond ? x1 : x2` with `R3 = cond`: `MOVN x, R1, R3` then `MOVZ x, R2, R3`. Both execute; only one writes `x`.
- Example: if-converted `BEQZ` code is `ADDI R4, R2, 1`, `ADDI R5, R3, 1`, `MOVN R2, R4, R1`, `MOVZ R3, R5, R1`: 4 instructions, no branch.

### Predicate register
A 1-bit register that holds the true/false result of an earlier condition check and gates whether a predicated instruction writes its destination. Itanium has 64 of them.
- It is written by a predicate-set instruction such as `MP.EQZ`.

### Predicate-set instruction
An instruction that evaluates a condition and writes the result into predicate registers for later predicated instructions to use.
- Example: Itanium `MP.EQZ P1, P2, R1` tests R1 == 0 and sets P1 true and P2 false if so, the reverse otherwise. P1 and P2 always hold opposite values.
- Example: after `MP.EQZ P1, P2, R1`, `(P2) ADDI R2, R2, 1` and `(P1) ADDI R3, R3, 1` both execute, but only the one with a true predicate writes.

### Predication
A response to a control hazard that makes no guess: it fetches and executes the work of both the taken and the not-taken directions, then keeps the results of the correct path and discards the rest.
- There is never a misprediction penalty, and there is always waste from the wrong path.
- Contrast: branch prediction is usually free and occasionally costly; predication is never costly but always paid.
- Predication loses on loops (the exit path is wasted nearly every iteration), calls and returns (there is no not-taken path), and large if-then-else blocks. It can win on small if-then-else blocks, depending on predictor accuracy.
- Hardware support: conditional moves or full predication.
- (L11) A VLIW ISA feature, often full or extensive, in which an operation carries a predicate (a condition register) and takes effect only when the predicate is true. It lets the compiler convert branches into straight-line code that it can schedule freely.
- Also in: L11.

### Predication waste
The work predication spends on the path that turns out to be wrong. For paths of equal length it is at most 50% of in-flight work, reached only while both paths are still being fetched; instructions after the merge point are always useful.

### Qualifying predicate (qp)
The field in every Itanium instruction that names the predicate register deciding whether the instruction's destination is written.
- An Itanium instruction is 41 bits; the qp is the 6 least significant bits, naming one of 2^6 = 64 one-bit predicate registers. The other 35 bits hold the opcode and register fields.
- The qp names the gating predicate register, not the register being compared; the comparison happens earlier, in a predicate-set instruction.
- Example: `(P2) ADDI R2, R2, 1` writes R2 only if P2 is true.

### Select
The step after if conversion that picks which path's result survives, as in `x = cond ? x1 : x2`. It must be done without a branch.
- A branch-based select moves the hard-to-predict branch back into the code; with one select per converted variable, one possible misprediction can become several. A correlating predictor can learn that later selects follow the first.
- Implemented without a branch by a conditional move, or eliminated by full predication.

### Small if-then-else
An if-then-else with short paths, the case where predication can beat branch prediction. Predication's waste grows with path length, while a misprediction costs about the same however short the paths are.
- Example: 5 instructions per path and a 50-instruction penalty break even at a 10% misprediction rate (90% accuracy); below 90% accuracy, predicate.

## L06 Instruction Level Parallelism

### Architectural register
A register name that the programmer and compiler use in instructions, such as `R1` in `ADD R1, R2, R3`. A processor that renames registers has fewer architectural registers than physical registers.
- Contrast: physical register, an actual storage location in the processor that holds a value.

### Control dependency (L06)
See Control dependency (L03).

### Cycles per instruction (CPI) (L06)
See Cycles per instruction (CPI) (L02).

### Dependency chain
A sequence of instructions in which each one has a RAW dependency on the one before it. On the ideal processor, with one-cycle execution, the length of the longest chain equals the number of cycles the program needs.
- A RAW dependency that does not lengthen the longest chain costs nothing on the ideal processor.
- Example: five instructions in two chains, I1 to I2 and I3 to I4 to I5, take 3 cycles, CPI = 3 / 5 = 0.6; a single chain through all five gives CPI = 1.
- (L10) As dependence chain: a sequence of instructions in which each needs the result of the one before it. A chain allows at most one instruction per cycle however wide the hardware is. Some chains are required by the computation; others come from how the code was written and can be removed by the compiler.
  - Example: `ADD R8, R2, R3`, `ADD R8, R8, R4`, `ADD R8, R8, R5` is a chain through R8 that takes 3 cycles.
- Also in: L10.

### False dependency (L06)
See False dependency (L03).

### Forwarding (L06)
See Forwarding (L03).

### Ideal processor
The imaginary reference processor used to define ILP. It completes an entire instruction in 1 cycle, can complete any number of instructions in the same cycle, and has unlimited hardware and perfect same-cycle branch prediction. Its only constraint is that it obeys true (RAW) dependencies.
- Without the RAW rule it would run any program in one cycle and produce wrong results.
- It cannot be built as described; later lessons show how real hardware approaches it.

### In-order execution
Executing instructions in program order, so an instruction cannot start before an older instruction that is still waiting. When the next instruction stalls on a dependency, independent instructions behind it stall too.
- It is the main limit on IPC for a wide-issue in-order processor.
- Example: on a 3-issue in-order processor, a program with ILP 3 reaches IPC 2 because I4 cannot pass the waiting I3.
- Contrast: out-of-order execution, which lets ready instructions pass stalled ones.

### Instruction-level parallelism (ILP)
The IPC a program achieves on the ideal processor, where only true dependencies limit execution. It is a property of the program, not of any processor, and measures how much parallelism exists in the code.
- Formula: ILP = number of instructions / number of cycles on the ideal processor.
- Method: rename registers (or simply mark only RAW dependencies), place each instruction one cycle after the latest of its producers, count the cycles, divide.
- Upper bound: ILP >= IPC on any real processor.
- Example: five instructions where only I5 depends on I1 and I3 take 2 cycles, ILP = 5 / 2 = 2.5.
- Asking for the ILP of a program on a specific processor has no meaning; the meaningful question is its IPC on that processor.
- (L07) The number of instructions per cycle an ideal machine could run on a program, limited only by its true data dependencies. It is a property of the program, typically well above 1.
  - Contrast: Instructions per cycle (IPC), what a real processor achieves.
- (L10) The amount of work in a program that could in principle run at the same time, measured as instructions per cycle on an ideal machine. Dependence chains in the program and the hardware's limited window both cap it.
  - Formula: ILP = instructions / cycles on the critical path.
  - Example: the six-instruction add-subtract chain has ILP 6 / 6 = 1; after tree height reduction it has 6 / 3 = 2.
  - Difference: L06 treats ILP as a property of the program alone; L10 also counts the hardware's limited window as a cap on it.
- (L11) Independent instructions in a program that can execute at the same time. An OoO processor finds ILP at run time in hardware; a VLIW processor relies on the compiler to find it and pack it into each long instruction.
  - Difference: L11 uses ILP for the independent instructions themselves, where L06 and L07 use it for an instructions-per-cycle figure.
- Also in: L07, L10, L11.

### Instructions per cycle (IPC)
The number of instructions executed divided by the number of clock cycles. On a real processor it depends on the program and on the processor's issue width, functional units, branch prediction and execution order.
- Formula: IPC = instructions / cycles = 1 / CPI.
- Contrast: ILP, the IPC of the same program on the ideal processor, which is never lower.
- (L07) The number of instructions a real processor completes per cycle on a program. It falls short of ILP because of control, false, true and structural dependencies.
  - Remedies: branch prediction (control), register renaming (false), out-of-order execution (true), wider issue (structural).
- (L08) Average number of instructions a processor completes per cycle. A machine that issues one instruction per cycle has IPC at most 1, whatever its commit width.
- (L10) The number of instructions a processor completes per clock cycle. Raising it is the goal of every technique in L10.
  - Contrast: Cycles per instruction (CPI), its inverse.
- Also in: L07, L08, L10.

### Issue width
The number of instructions a processor can start per cycle. A finite width caps IPC even when more independent instructions are ready.
- Example: a 2-issue processor needs at least 3 cycles for 5 instructions, so IPC is at most 5 / 3 even if the program's ILP is 2.5.
- (L10) The maximum number of instructions a processor can issue in one cycle.
  - Example: the lesson's 4-issue in-order machine looks at the next four instructions each cycle and issues as many as it can in program order, stopping at the first whose operands are not ready.
- (L11) Written N: the number of instructions a superscalar processor can start per cycle, or the number of operations a matching VLIW instruction holds. An N-issue superscalar starts up to N instructions per cycle; the matching VLIW starts one instruction holding N operations.
- Also in: L10, L11.

### Narrow-issue processor
A processor that can start only about 1 to 3 instructions per cycle (the lecture says one, two, maybe three). For an in-order narrow-issue processor, the issue width is the main limit on IPC, and in-order execution costs comparatively little.
- The boundary with wide issue is approximate.
- Contrast: wide-issue processor, about 4 or more instructions per cycle.

### Out-of-order execution
Executing instructions in an order other than program order, so an instruction stalled on a true dependency does not block independent instructions behind it.
- It is one of three requirements for IPC to approach ILP, with wide issue and elimination of false dependencies.
- Contrast: in-order execution.
- (L07) Executing, in each cycle, any instruction whose inputs are ready, instead of waiting for older instructions to go first. It cannot remove true dependencies but hides their cost by letting independent work run while a dependent instruction waits.
  - In Tomasulo's algorithm, issue is in order, while dispatch and write result are out of order.
- Also in: L07.

### Perfect branch prediction
The ILP assumption that every branch is predicted correctly in the same cycle it is fetched, before it executes. The ideal processor therefore never fetches or squashes wrong-path instructions, and control dependencies add no delay.
- (L10) An assumption in the lesson's analyses that every branch is predicted correctly, so the first instruction of the next iteration can issue in the same cycle as the current iteration's branch.
- Also in: L10.

### Physical register
An actual storage location in the processor where a register value can be held. There are more physical registers than architectural registers, which lets renaming give each result its own location.
- Contrast: architectural register, the name used in the program.

### Read after write (RAW) (L06)
See Read after write (RAW) (L03).

### Register allocation table (RAT)
The table that records, for each architectural register, the physical register currently holding its value. It is indexed by architectural register. Much of the literature calls it the register alias table.
- Example: after renaming `ADD R1, R2, R3` to `ADD P17, P2, P3`, the RAT entry for R1 points to P17.
- (L07) As register alias table: a table with one entry per architectural register that says where the register's latest value comes from. A blank entry means read REGS; an entry holding an RS name means wait for that RS's result. Also called the register allocation table.
  - At issue, the destination's entry is set to the issuing RS, overwriting any older producer.
  - At write result, the entry is cleared only if it still holds the broadcasting tag.
  - If issue and write result update the same entry in one cycle, the issue's write wins, since it names the newer producer.
- (L08) As register alias table: the table that maps each architectural register to where its latest value is: an empty entry means the register file, otherwise a ROB entry (in plain Tomasulo, an RS). Also called the register allocation table. With a ROB it is written at issue and cleared at commit, never at broadcast.
- Also in: L07, L08.

### Register renaming
Rewriting each instruction during fetch and decode so that it names physical registers instead of architectural ones. Because no storage location is reused for two different results, WAR and WAW dependencies disappear; RAW dependencies remain.
- Rule: look up each source register in the RAT, then assign a new free physical register to the destination and update its RAT entry.
- Sources are looked up before the destination is remapped, so `ADD R1, R1, R2` reads the old R1.
- Example: three writes to R2 renamed to P7, P9 and P11 turn a 6-cycle serial chain into three independent pairs, CPI from 1 to 1/3, IPC from 1 to 3.
- (L07) Giving each new result its own storage name so that reuse of a register name no longer creates WAR or WAW hazards. In Tomasulo's algorithm the RAT renames each destination register to the reservation station that will produce it.
  - Example: I2 and I4 both write F1. When I4 issues, the RAT entry for F1 goes from RS4 to RS3; I3, which recorded RS4 earlier, still gets I2's value.
- (L10) Giving a value a different register name so that instructions which only appeared dependent through register reuse become independent. The compiler can rename only while it has free registers, so code with many live values limits it.
  - Example: renaming the second group's R1 to R10 (in the LW, ADD and SW) lets the scheduling quiz program run in 6 cycles instead of 8.
  - Example: in the unrolled and scheduled array loop, the second copy uses R10 instead of R2 so the two loads no longer share a destination.
- Also in: L07, L10.

### Register versioning
A scheme for false dependencies that keeps every written value of a register as a separate version. Each reader takes the version produced by the closest earlier writer in program order, regardless of which write happened last in time.
- It is correct but complicated and slow to build, since every read must search the stored versions; register renaming gets the same result with a mapping table.

### Stall (L06)
See Stall (L03).

### Structural dependency
A dependency that arises when the hardware cannot do everything that is ready in the same cycle, such as two ready additions with only one adder. It is a property of the processor, not the program.
- ILP ignores structural dependencies by assuming unlimited hardware.
- Example: with one ADD/SUB/XOR unit, a program with ILP 2.5 reaches IPC 5 / 4 = 1.25.
- (L07) A stall that occurs when an instruction is ready but no hardware resource is free to run it that cycle. Wider issue, with more resources, reduces it.
  - Difference: L06 defines it as the dependency on hardware; L07 defines it as the stall that results.
- Also in: L07.

### Superscalar processor
A processor that can start more than one instruction per cycle. An out-of-order superscalar processor can also start them out of program order.
- (L08) A processor that handles more than one instruction per cycle on average. Every stage must be widened: fetch more bytes per cycle, several decoders, multiple in-order issues, several execution units (more than one of the most common types, since programs have many more adds than multiplies), several broadcast buses, and multiple in-order commits.
  - Broadcast cost: every RS compares each awaited tag against every bus, so RS cost grows roughly O(n) with n results broadcast per cycle; an RS watching three buses costs at least three times one watching a single bus.
  - Limit: IPC is set by the narrowest stage.
- (L11) A processor that executes more than one instruction per cycle, up to its issue width N.
  - Contrast: VLIW, which issues one long instruction per cycle holding N operations.
- Also in: L08, L11.

### True dependency (L06)
See Read after write (RAW) (L03).

### Wide-issue processor
A processor that can start about 4 or more instructions per cycle. If it executes in order, in-order execution is the main limit on IPC; if it executes out of order and eliminates false dependencies, its IPC comes closest to ILP.
- Remaining limits for a wide-issue out-of-order processor: true dependencies, finite resources and imperfect branch prediction.
- Contrast: narrow-issue processor.

### Write after read (WAR) (L06)
See Write after read (WAR) (L03).

### Write after write (WAW) (L06)
See Write after write (WAW) (L03).

## L07 Instruction Scheduling

### Address generation unit (ADDR)
The unit in Tomasulo's datapath that computes the memory address of a load or store at issue, before the instruction goes to the load buffer or store buffer.
- Example: `L.D F6, 34(R2)` with R2 = 100 gets address 134.

### Broadcast bus priority
The rule that decides which execution unit uses a single shared broadcast bus when two units finish in the same cycle. The other unit waits a cycle. The usual heuristic gives priority to the slower unit (for example MUL over ADD), because its instruction has been in flight longest and is the likeliest to have dependents already waiting.
- Oldest result first is more accurate but needs hardware to track and compare ages, and adds little in practice.
- Contrast: Multiple broadcast buses, which avoid the conflict by adding buses instead of making one unit wait.

### Capture
The latching of a broadcast result into a reservation station operand slot whose tag matches the tag on the bus. Capture is what turns a waiting operand into a value and makes the instruction ready to dispatch.
- One broadcast can be captured by several RSes, and by both operands of one RS, in the same cycle.
- Capture and dispatch in the same cycle is typically not allowed; the RS's new "operands available" status is seen by the dispatch logic in the next cycle. Extra hardware can allow it.

### Common data bus (CDB)
The broadcast bus that carries a finished result, tagged with its RS name, from an execution unit or memory to the register file, the RAT, every reservation station operand slot and the store buffer.
- It carries only the RS tag and the value, not a destination register name; the RAT records which register is waiting on that tag.

### Control dependency (L07)
See Control dependency (L03).

### Dispatch
The Tomasulo step that moves an instruction from its reservation station to a free execution unit. It requires actual values for all operands, not tags, and a free unit of the right type.
- Instructions dispatch out of program order, as soon as their operands are ready, regardless of age.
- When several ready instructions compete for one unit, a selection policy picks one: oldest first, most dependencies first, or random.
- Issue and dispatch of the same instruction in one cycle is typically not allowed, because the RS entry is still being written.
- (L08) With a ROB: an RS with both operand values and a free execution unit sends the opcode, operands and destination tag to the unit. With a ROB the RS is freed at dispatch, because the ROB entry, not the RS, names the result.
  - Contrast: plain Tomasulo, where the RS stays occupied until the broadcast because its name is the result tag.
  - Contrast: some speculative designs free the RS only at broadcast, which can cause structural stalls at issue.
  - Difference: in the L08 ROB examples an RS whose operands are ready dispatches in the cycle it issues, and an RS can dispatch in the cycle it captures a broadcast; execution starts the cycle after dispatch. L07 problems typically disallow both.
- Also in: L08.

### False dependency (L07)
See False dependency (L03).

### Floating-point register file (REGS) (L07)
See Register file (REGS) (L03).

### Instruction queue (IQ)
A first-in, first-out queue that holds fetched instructions in program order until they issue. Issue always takes the instruction at its head.

### Instruction window
The set of upcoming instructions the processor examines when looking for work to schedule. The original Tomasulo design examined a few; modern processors examine hundreds.
- (L10) The finite span of upcoming instructions the hardware can examine for independent work, bounded by structures such as the reorder buffer (ROB). Independent instructions outside it cannot help even though the independence exists. The compiler is not bound by it and can move distant independent instructions close enough to land in the window.
  - Example: `ADD R7, R8, R9` far below a dependence chain never enters a full ROB in time to overlap with the chain.
- (L11) The set of upcoming instructions an OoO superscalar processor examines to find independent work. It holds many more than N instructions, which is a major source of the OoO core's hardware cost.
- Also in: L10, L11.

### Instruction-level parallelism (ILP) (L07)
See Instruction-level parallelism (ILP) (L06).

### Instructions per cycle (IPC) (L07)
See Instructions per cycle (IPC) (L06).

### Issue
The first Tomasulo step: the next instruction in program order moves from the IQ to a free reservation station of the right type (or to the address unit for a load or store). For each source operand, the RAT supplies either a value from REGS or the tag of the producing RS. The destination register's RAT entry is then set to this RS.
- If no RS of the right type is free, issue stalls, and since issue is in order, everything behind it stalls too.
- Original Tomasulo issues at most one instruction per cycle.
- Issue must be in order so that each instruction sees the renames made by earlier ones.
- (L08) With a ROB: the in-order step that moves an instruction from the instruction queue into an RS and into the ROB entry at the Issue pointer; it needs both a free RS of the right kind and a free ROB entry. The ROB entry records the destination with Done = 0, sources are read through the RAT, and then the RAT entry for the destination is pointed at the new ROB entry.
  - Source operands: if the RAT names a done ROB entry, copy its VAL; if not done, store the ROB tag and wait; otherwise read REGS.
  - Order: read sources before renaming the destination, or an instruction like `R1 = R1 * R3` would wait on its own result.
  - Other names: Allocate, Dispatch.
- Also in: L08.

### Load buffer (LB)
The buffer where a load waits with its computed address until it accesses memory. The loaded data returns over the CDB, not through the LB.
- Contrast: Store buffer (SB), which holds both an address and the data to write.

### Memory dependency
A dependency between a load and a store, or two stores, to the same address. As with registers there are three kinds, defined by program order: RAW (store then load, true), WAR (load then store, false) and WAW (store then store, false).
- Tomasulo's algorithm handles them by keeping loads and stores in program order among themselves. This is correct for all three cases but makes a ready load wait behind an unrelated store.
- Detecting same-address pairs and reordering the rest is harder than for registers, because an address is known only after it is computed. Modern processors do it.
- (L09) A dependency between two memory instructions that access the same location, for example a load that must read the value an earlier store wrote (a RAW dependency through memory). Register renaming and reservation stations cannot see it, because the instructions may name entirely different registers.
  - Example: `SW R1, 0(R3)` then `LW R2, 0(R4)` depend on each other only if R3 and R4 hold the same address, which is known only once both addresses are computed.
- Also in: L09.

### Most dependencies first
A dispatch selection policy that picks the ready instruction with the most dependent instructions waiting on it. It is best in principle but hard to build, since it must search all RSes to count dependents, which costs power.

### Multiple broadcast buses
A design that gives each execution unit its own broadcast bus so that several results can be broadcast in the same cycle. Every RS operand slot needs one tag comparator per bus and a way to select which bus to latch from, and REGS and the RAT need extra write paths.
- Formula: comparators per operand = number of buses (linear growth).
- Contrast: Broadcast bus priority, the more common single-bus alternative.

### Oldest first
A dispatch selection policy that picks the ready instruction that has waited in its RS longest. It is easy to build, performs between random and most dependencies first, and is fair because no instruction starves. It is the practical default.
- It only breaks ties among ready instructions; it never makes a ready instruction wait for an older one that is not ready.

### Operand fields (Vj, Vk, Qj, Qk)
The per-operand fields of a reservation station entry in the long example. Vj and Vk hold operand values once known; Qj and Qk hold the tags of the RSes that will produce missing operands. An entry is ready when both Q fields are empty.

### Out-of-order execution (L07)
See Out-of-order execution (L06).

### Random selection
A dispatch selection policy that picks any ready instruction. It is easy to build and still correct, since every entry eventually dispatches, but it has no systematic advantage and usually performs worst of the three policies.

### Read after write (RAW) (L07)
See Read after write (RAW) (L03).

### Register alias table (RAT) (L07)
See Register allocation table (RAT) (L06).

### Register renaming (L07)
See Register renaming (L06).

### Reservation station (RS)
A buffer entry where an issued instruction waits until its operands are ready, holding each operand as a value or as the tag of the producing RS. Each execution unit type has its own RSes, for example adder RSes for ADD and SUB and multiplier RSes for MUL and DIV.
- In this lesson an RS is freed at write result, not at dispatch.
- Whether a freed RS can be reallocated in the same cycle is a per-problem setting.

### Same-cycle combinations
The per-problem rules for which Tomasulo operations may act on the same instruction or entry in one cycle. Typical defaults:
- Issue and dispatch of one instruction: typically no.
- Capture of the last operand and dispatch: typically no; extra hardware can allow it.
- Issue and write result on the same RAT entry: yes, and the issue's write wins.
- Free and reuse an RS: set by the problem.

### Stale broadcast
A broadcast whose tag no RAT entry holds any more, because a later instruction renamed the destination register. Waiting RSes still capture the value, but REGS and the RAT are left alone, since later readers of the register must get the newer producer's result.
- Example: DIV F4 issues to RS4, then ADD F4, F4 issues to RS2. When RS4 broadcasts, RS2 captures the value, but F4 in REGS is not written.

### Store buffer (SB)
The buffer where a store waits with its address and the data to write. It watches the CDB so that a store waiting for its data picks it up when broadcast, then writes memory.
- Contrast: Load buffer (LB), which holds only an address.

### Structural dependency (L07)
See Structural dependency (L06).

### Tag (reservation station)
The name of the reservation station that holds an instruction, used as the identity of that instruction's result. RS operand slots and RAT entries hold tags for values not yet produced, and a broadcast carries the tag with the value so that matching slots capture it.

### Timing table
A condensed record of a Tomasulo problem that lists, per instruction, the cycle of issue, execute (dispatch) and write result, instead of the full RS contents.
- Formula: write result = dispatch cycle + latency.
- A waiting instruction dispatches one cycle after the latest write among its producers, not before the cycle after its own issue, and not while its unit is busy.
- Check the write-result column for collisions on a single bus; a postponed write shifts every dependent instruction.

### Tomasulo's algorithm
An out-of-order execution technique from the 1960s, first used in the floating-point unit of the IBM System/360 Model 91. It tracks which instructions have ready inputs and performs register renaming, using an IQ, reservation stations, a RAT and a common data bus, in three steps: issue, dispatch and write result.
- The original handled only FP instructions, examined a few instructions, and had rudimentary, imprecise exception handling.
- Loads and stores are kept in program order; arithmetic instructions execute out of order.
- Its structure is close to what modern out-of-order processors use.

### Wider issue
A processor design that handles more instructions per cycle with more resources, which reduces structural dependencies.

### Write after read (WAR) (L07)
See Write after read (WAR) (L03).

### Write after write (WAW) (L07)
See Write after write (WAW) (L03).

### Write result
The last Tomasulo step, also called broadcast. A finished unit puts its RS tag and result on the CDB; waiting RSes capture it. If a RAT entry still holds that tag, REGS is written and the entry cleared. The RS is then freed.
- Results are written in the order they are produced, not program order.
- (L08) As broadcast with a ROB: the step in which a finished instruction puts its result and its ROB tag on the bus. Waiting RSes capture the value as in Tomasulo, but the result goes into the VAL field of the instruction's ROB entry and sets its Done bit; REGS and the RAT are left unchanged.
  - Contrast: Tomasulo without a ROB, where the broadcast writes REGS and points the RAT back at REGS if the RAT still names the RS.
  - Also called: write result.
- Also in: L08.

## L08 Reorder Buffer

### Architectural register file (ARF) (L08)
See Register file (REGS) (L03).

### Branch misprediction recovery with a ROB
The procedure that undoes a mispredicted branch. In the lecture's basic scheme it runs once the Commit pointer reaches the branch's entry, which is flagged as mispredicted when the branch resolves; the lecture adds that recovery can also start earlier, depending on the misprediction strategy. At that moment REGS holds exactly the state right before the branch, because every older instruction has committed and no younger one has.
- Step 1: empty the ROB by moving the Issue pointer to the Commit pointer, discarding the wrong-path entries.
- Step 2: point every RAT entry back at REGS.
- Step 3: drain wrong-path instructions from the RSes and execution units so they never broadcast.
- Step 4: resume fetch at the correct PC.
- Contrast: plain Tomasulo, where wrong-path results may already be in the registers and cannot be undone.

### Broadcast (L08)
See Write result (L07).

### Commit
The step that makes an instruction's result permanent: the entry at the Commit pointer, if done, copies its VAL into its destination register, updates the RAT if needed, is freed, and the pointer advances. Commit happens in program order and is what counts as "executed" from outside the processor.
- Example: a one-wide processor commits at most one entry per cycle; a superscalar one can commit several consecutive done entries per cycle, still in order.
- Other names: Retire, Graduate, Complete. "Complete" is misleading, because an instruction finishes executing before it commits.
- Contrast: broadcast, which happens out of order and only fills the ROB.

### Commit pointer
The ROB pointer that marks the oldest instruction still in the ROB, the next one to commit. It advances when that entry is done and its value has been written to the register file. The lecture calls it the tail; many textbooks call it the head of the FIFO, so state the role (commit end) when using either name.
- Contrast: Issue pointer, the issue end, where new instructions enter.

### Committed (instruction status)
The status of an instruction whose result has moved from the ROB to the register file and which has left the pipeline.
- Contrast: Done, where the result is in the ROB but not yet in the register file.

### Correct out-of-order execution
The rule set that keeps Tomasulo's speed while making exceptions and mispredictions recoverable: execute out of order, broadcast out of order, but deposit values into registers in program order. When an instruction writes its register, every older instruction has already written its result without a fault or misprediction, so nothing needs undoing.
- Contrast: plain Tomasulo, which writes registers as soon as results broadcast.

### Destination tag (Dst-Tag)
The RS field that names the ROB entry an instruction's result will be broadcast under. With a ROB, the ROB entry number is the tag, not the RS.
- Example: `R1 = R2 + R3` issued into ROB6 has Dst-Tag ROB6.

### Dispatch (L08)
See Dispatch (L07).

### Done bit
A one-bit ROB entry field that is 1 when VAL holds a valid result and 0 while the instruction has not produced its result. It is needed because an entry is allocated at issue, long before the result exists. It is set at write result; commit only reads it.
- Done (status): the result is computed and written to the ROB but not committed.

### Exception handling with a ROB
The ROB treats an exception as one more kind of result: the faulting instruction's entry is marked "exception" and nothing else happens until the Commit pointer reaches it. Then every older instruction has committed and none younger has; the faulting instruction and everything after it are flushed and control jumps to the handler.
- Example: a page-faulting load is marked, handled when it reaches commit, the page is brought from disk, and execution resumes at the load.
- Result: a precise return point, and phantom exceptions are never handled.

### Executing (instruction status)
The status of an instruction that has left its RS and is in a functional unit, with its result not yet broadcast.
- Contrast: Done, where the result is broadcast and in the ROB.

### First in, first out (FIFO)
A queue discipline in which entries leave in the order they entered. The ROB is a FIFO with entries in program order, entering at the Issue pointer and leaving at the Commit pointer (the lecture calls them head and tail respectively; many textbooks use the opposite names).
- (L12) As a replacement policy: it ejects the block that has been in the set longest, treating the set as a queue.
  - Example: with A and B in a 2-line set, C ejects A, then D ejects B, then E ejects C.
- Also in: L12.

### Flush (L08)
See Flush (L03).

### Imprecise exception problem
The flaw of the original Tomasulo design: results are written to registers out of order, so when an instruction faults the registers hold a mix of older and newer values that matches no point in program order.
- Example: DIV F10, F0, F6 faults on F6 = 0 at C40, but a later MUL has already overwritten F0, so re-executing the DIV after the handler gives a wrong F10.
- Also applies to: branch mispredictions, where a wrong-path instruction has already written its register.

### In-order and out-of-order stages
In an out-of-order processor only the middle stages run out of order. Fetch, decode and issue are in order so renaming through the RAT finds dependences correctly; dispatch, execute and broadcast follow data readiness and are out of order; commit and release of the ROB entry are in order to give the outside view of program-order execution.
- Contrast: a strictly in-order processor, where dispatch, execute and broadcast are also in order.

### Instructions per cycle (IPC) (L08)
See Instructions per cycle (IPC) (L06).

### Issue (L08)
See Issue (L07).

### Issue and dispatch terminology
The course follows the Tomasulo paper: issue puts an instruction into an RS and ROB entry, dispatch sends a ready RS to an execution unit. Other writers swap the names: "dispatch" for this course's issue (into the RS and ROB), and "issue" or "execute" for this course's dispatch (from the RS to the unit). Context decides which stage is meant.

### Issue pointer
The ROB pointer that marks the free entry the next issued instruction will take; issue fills it and advances it. The lecture calls it the head; many textbooks call it the tail of the FIFO, so state the role (issue end) when using either name. Entries from the Commit pointer up to, but not including, the Issue pointer are in flight; both pointers wrap, so the ROB is a circular buffer.
- Contrast: Commit pointer, the commit end.

### Outside view of "executed"
From outside the processor, an instruction counts as executed only when it commits. Internally the processor runs ahead out of order and down wrong paths, but the programmer sees only committed instructions, in program order.
- Example: a wrong-path DIV that fully executes is flushed at the mispredicted branch's commit and is never visible.

### Phantom exception
An exception raised by an instruction on a mispredicted path, one that should never have executed. Without a ROB the processor may already be in the handler before learning of the misprediction. With a ROB the exception is only recorded in the entry; commit reaches the mispredicted branch first, and recovery flushes the faulting instruction.
- Example: `BEQ` predicted not taken but taken; the fall-through `DIV R0,R0,R5` with R5 = 0 divides by zero speculatively.

### Precise exception
An exception handled so that the machine appears to have stopped just before the faulting instruction: every older instruction has completed and no younger one has changed state. The ROB provides it by deferring exception handling to commit.
- Contrast: imprecise exception problem in plain Tomasulo.

### RAT update on commit
At commit the value is always written to the destination register in REGS, but the RAT entry for that register is reset to point at REGS only if it still names the committing ROB entry. If it names a newer entry, it is left alone, because a younger producer of that register is still in flight.
- Example: I2 writes R1 into ROB2, I6 later writes R1 into ROB6; when I2 commits, R1 = 12 goes to the ARF but RAT R1 stays at ROB6.
- Reason for the "redundant" writes: REGS always matches program state at the commit point, so recovery is just flush the ROB and reset the RAT.

### Register alias table (RAT) (L08)
See Register allocation table (RAT) (L06).

### Reorder buffer (ROB)
A FIFO table that remembers program order after issue and holds each instruction's result from broadcast until it can be written to the register file at in-order commit. Its entries also serve as the result tags. It lets an out-of-order processor handle exceptions and branch mispredictions precisely.
- Fields: REG (destination register), VAL (result), Done (result valid).
- Not its job: holding source operands (the RS does) or choosing the execution unit (the RS group does).

### ROB entry fields
Each ROB entry has at least REG, the destination architectural register written at commit; VAL, the result, where the broadcast is written instead of the register; and Done, a bit set when VAL is valid. A branch writes no register and records `/` as REG.

### RS freed on broadcast
An alternative policy in which an RS stays occupied until its instruction broadcasts, not until it dispatches. Speculative processors use it to keep an instruction until they are sure it should have executed. With few RSes it causes structural stalls at issue that delay every later instruction, since issue is in order.
- Example: with 2 MUL/DIV RSes held by a DIV and a MUL, the next MUL waits until C14 to issue.
- Contrast: RS freed on dispatch, the default with a ROB.

### Superscalar processor (L08)
See Superscalar processor (L06).

### Unified reservation stations
A design that pools all RSes into one shared array instead of fixed groups per execution unit; an issuing instruction takes any free entry. Issue stalls on RSes only when the whole pool is full, so expensive RSes sit idle less.
- Cost: dispatch logic must scan a mixed pool each cycle, pick a ready instruction for each unit, and route it there.
- In practice one pool usually serves a group of units, not every unit in the processor.
- Contrast: separate RSes, where a full MUL/DIV group stalls issue while ADD/SUB RSes stay empty.

### Weakest stage
The narrowest pipeline stage, which caps achievable IPC. If one stage handles only 3 instructions per cycle, the pipeline averages at most 3, however wide the others are.

### Wrong-path instruction (L08)
See Wrong-path instruction (L04).

## L09 Memory Ordering

### Addr field
The LSQ field that holds the memory address a load or store accesses. It stays empty until the instruction has computed its address.
- Example: a store whose base register waits on a cache miss sits in the LSQ with an empty Addr field.

### Completed bit (C)
The LSQ bit that is set when a load or store has completed. It does not mean committed: the LSQ removes an entry at commit, so a committed bit would never be seen set.
- Example: a store has C set once its address and value are known, while it still waits to commit.

### False register dependency (L09)
See False dependency (L03).

### Go-anyway load execution
The most aggressive load policy (option 3): a load proceeds as soon as its own address is known. It checks only the earlier stores whose addresses are already known; if one matches, it forwards from or waits for that store, and if none matches, it ignores the unresolved stores and reads memory.
- Recovery: when an unresolved store later computes an address matching a completed later load, that load and the instructions after it re-execute.
- Most modern processors use this policy, because an unresolved earlier store rarely writes the location a later load reads.

### In-order load-store execution
A policy in which loads and stores execute in program order relative to each other, while all other instructions may still execute out of order. A load may not access memory until every earlier store is done for ordering purposes.
- It is always correct and never needs recovery.
- Cost: a load with an unrelated address can wait for the full latency of an earlier cache miss, and its own miss is added on top instead of overlapping.
- Example: in the lesson quiz, three 40-cycle misses take 126 cycles in order against 44 cycles fully out of order; the 44 is safe only if the load and store addresses differ, and the lecture accepts that risk and relies on recovery.

### In-order loads and stores
The most conservative load policy (option 1): a load does not execute until all earlier instructions have completed. Every store address and value is then known, so the load always picks the right source.
- Cost: one slow instruction, such as a load that misses in the cache, holds up every later memory instruction.
- Contrast: In-order load-store execution, which orders only memory instructions among themselves.

### L/S bit
The one-bit LSQ field that marks an entry as a load or a store.

### Load conflict prediction
A refinement of go-anyway load execution in which the processor predicts which loads are likely to conflict with an earlier unresolved store. Predicted loads wait; the rest proceed speculatively.

### Load word (LW)
A load instruction that reads one word from memory into a register. `LW R2, 0(R4)` reads address R4+0 into R2.

### Load-store queue (LSQ)
A structure like the reorder buffer that holds only loads and stores, allocated in program order and removed at commit. Each entry holds a load/store bit, an address, a value and a completed bit. It lets loads take values from uncommitted stores and detects loads that ran too early.
- For memory instructions it takes the place of a reservation station: a load or store needs a ROB entry and an LSQ entry at issue.
- A load or store committing advances both the ROB head and the LSQ head; a store's commit also sends its write to memory.
- Contrast: Reservation station (RS), which captures operands for one non-memory instruction and never hands values to later instructions.

### Memory dependency (L09)
See Memory dependency (L07).

### Oldest pointer
The LSQ pointer that marks the entry that commits next. It advances one entry per commit.

### Program counter (PC) (L09)
See Program counter (PC) (L03).

### Sequence number (Seq)
A number that increments with every instruction, recorded in the LSQ to identify entries and their program order.

### Stale value
A value a load read from memory before an earlier store to the same address wrote it, so the load missed the value it should have seen in program order. A load holding a stale value must re-execute, along with the instructions after it, since some of them may have used the wrong value. The lecture does not describe a narrower scheme that redoes only the consumers.

### Store commit
The point at which a store writes memory: when it reaches the head of the ROB and retires, not when it executes. Until then the store may still be cancelled by a branch misprediction or an exception, and undoing a memory write would require saving and restoring the old value.
- As a result, memory only holds values from committed instructions, and execution can stop at any commit boundary with a consistent memory state.
- This is the memory counterpart of the architectural register file, which also changes only at commit.

### Store done for ordering
The condition under which a later load may be checked against a store: the store's address is known, and, if the addresses match, its value is known too. The store does not need to commit first.

### Store word (SW)
A store instruction that writes one word from a register to memory. `SW R1, 0(R3)` writes the value of R1 to address R3+0.

### Store-to-load forwarding
Supplying a load's value directly from the Val field of an earlier, uncommitted store to the same address in the LSQ, instead of reading memory. It is needed because the store has not written memory yet, so memory still holds an older value.
- If several earlier stores match, the load takes the youngest store that is still older than the load.
- If no earlier store matches, the load reads the cache or memory. Loads do not forward to other loads.
- From the store's side: when a store resolves, it must pass its value to every later load with the same address that has no younger store to that address in between.
- The value comes from the LSQ entry, not from a result broadcast, an RS or a ROB entry, since a store produces no register result.

### True register dependency (L09)
See Read after write (RAW) (L03).

### Unresolved store
A store in the LSQ that has not yet computed its address, often because its base register waits on a slow instruction. A later load cannot tell whether it depends on such a store.

### Val field
The LSQ field that holds the value a store will write or the value a load obtained.

### Wait for earlier store addresses
A load policy (option 2) in which a load waits until every earlier store has computed its address, but not until those stores have finished. It then compares addresses:
- No match: read memory.
- Match with the store's value ready: take the value by forwarding.
- Match with the value not ready: wait for the store to produce it.
- Cost: a load can still sit idle behind a store whose address depends on a cache miss.

## L10 Compiler ILP

### Argument registers
Registers that a calling convention reserves for passing parameters to a function, written A0, A1 and so on in the lesson's examples.
- Example: before `CALL AddSq` the caller loads the argument into A0; the function reads A0 and A1.
- Contrast: Return value register (RV), which carries the result back to the caller.

### Associativity
The property that regrouping a chain of the same operation does not change the result, as in `((a + b) + c) + d = (a + b) + (c + d)`. Tree height reduction is legal only when the operations involved are associative.
- Example: subtraction is not associative, `(a - b) - c` is not `a - (b - c)`, but the rule `a - b - c = a - (b + c)` turns it into additions that can be regrouped.

### Call overhead
The instructions a function call executes that do no useful work for the program: the parameter setup, the CALL, the RET, any parameter loads inside the function, and the copy of the return value out of RV. Function call inlining removes them.
- Example: in the inlining quiz, removing CALL and RET cuts the program from 10 cycles to 7.

### Calling convention
The agreed rules for how a caller and a function exchange values: which registers hold the parameters, which register holds the return value, and when the stack is used.
- Example: parameters go in A0 and A1, the result comes back in RV.

### Code bloat
Growth in static code size caused by replicating code, as loop unrolling and function call inlining do. The dynamic instruction count can fall while the static size rises.
- Formula: a loop with a body of B instructions and 2 overhead instructions, unrolled to n copies, has n x B + 2 instructions.
- Formula: inlining a body of B instructions at k call sites gives about k x B instructions instead of B + 1 + k.
- Example: unrolling the 5-instruction array loop once gives 8 instructions; inlining a 10-instruction function at 2 call sites grows the program from 13 to 20 instructions.
- (L11) Growth in VLIW program size caused by filling unused operation slots with NOPs. When operations depend on each other the compiler cannot place them in the same instruction, so it spreads them across instructions and pads the rest.
  - Example: with 4-operation instructions, fully dependent code is 4x the size of the equivalent superscalar program.
  - Instruction compaction with stop bits reduces it.
  - Difference: in L10 the growth comes from replicated code; in L11 it comes from NOP padding.
- Also in: L11.

### Critical path
The longest chain of dependent instructions in a piece of code, which sets its minimum execution time. Moving an instruction off the critical path lets dependent work start earlier.
- Example: in the 4-issue analysis, moving ADDI up next to the load takes it off the critical path and drops the loop CPI from 0.6 to 0.4.

### Cycles per instruction (CPI) (L10)
See Cycles per instruction (CPI) (L02).

### Dependency chain (L10)
See Dependency chain (L06).

### Dynamic instruction count
The number of instructions actually executed when the program runs, the first factor of the iron law. Loop unrolling and function call inlining both lower it.
- Example: the array loop over 1000 elements executes 5000 instructions; unrolled once it executes 4000.
- Contrast: Static code size, the number of instructions in the program text.

### Expression tree
A representation of a computation in which each operation is a node and its operands are its children. A long dependence chain is a tall, thin tree; with one-cycle operations and enough functional units, the tree's height is the minimum number of cycles the computation needs.

### False dependency (L10)
See False dependency (L03).

### Fix-up code
Code that trace scheduling inserts for the case where execution leaves the common path. When a check in the trace detects the departure, control goes to the fix-up code, which undoes or completes whatever the trace did out of order and then runs the off-path code correctly.

### Function call inlining
A compiler optimization that copies a function's body into the caller at the call site, so the call never happens. It removes the call overhead and merges the code before, inside and after the call into one region the scheduler can reorder.
- Example: `ADD RV, A0, A1` reached through CALL and RET becomes the single instruction `ADD R7, R7, R8` in the caller.
- Benefit: fewer instructions and lower CPI, two of the three iron law factors.
- Downside: code bloat, since the body is replicated at every call site.
- Rough rule, not stated in the lecture: inline a function when its body is shorter than the parameter setup, CALL and RET it replaces; the gain is largest for small functions.

### If conversion (L10)
See If conversion (L05).

### In-order processor
A processor that issues instructions strictly in program order: if an instruction must wait for an operand, every instruction behind it waits too. It cannot reorder code itself, so the compiler must hand it an already scheduled program.
- Example: the lesson's simple processor issues one instruction per cycle and has no reservation stations.

### Instruction latency
The number of cycles from when an instruction starts until its result is available to a dependent instruction. A producer with latency L forces L - 1 stall cycles before a dependent instruction placed right after it on a one-issue in-order machine.
- Example: with LW at 2 cycles and ADD at 3, an ADD right after its load stalls 1 cycle and a SW right after its ADD stalls 2.

### Instruction scheduling
A compiler technique that moves independent instructions into the stall slots after long-latency instructions such as loads. The goal is the one Tomasulo's algorithm pursues in hardware, but the compiler changes the program order itself before the code runs, which helps processors with a small window or none.
- Example: moving `ADDI R1, R1, 4` up after `LW R2, 0(R1)` cuts the array loop from 10 to 7 cycles per iteration.
- Caveat: moving an instruction past a memory operation that uses the register it changes requires adjusting that operation's offset.
- Contrast: Tomasulo's algorithm (L07) reorders at run time in hardware.

### Instruction window (L10)
See Instruction window (L07).

### Instruction-level parallelism (ILP) (L10)
See Instruction-level parallelism (ILP) (L06).

### Instructions per cycle (IPC) (L10)
See Instructions per cycle (IPC) (L06).

### Iron Law of Performance (L10)
See Iron Law of Performance (L02).

### Issue width (L10)
See Issue width (L06).

### Loop overhead
The instructions in each pass of a loop that exist only to keep the loop going: the index or pointer update and the branch back to the top. Loop unrolling makes them run less often.
- Example: in the array loop, `ADDI R1, R1, -4` and `BNE R1, R5, Loop`; unrolling once cuts them from 2000 executed instructions to 1000.

### Loop unrolling
A compiler technique that copies the loop body so one pass does the work of several original iterations, then adjusts the offsets of the copies and the loop counter update so the copies touch different elements. It lowers the dynamic instruction count by running the loop overhead less often and gives the scheduler more independent instructions, which lowers CPI.
- Example: `for (i = 1000; i != 0; i--) a[i] = a[i] + s;` unrolled once becomes `a[i]` and `a[i-1]` updated per pass with `i = i - 2`, 500 passes; in assembly the second copy uses `-4(R1)` and the ADDI becomes `-8`.
- Recipe: copy the work, adjust the offsets of the copies, adjust the counter update and branch.
- Downsides: code bloat; an iteration count unknown at compile time; a count that is not a multiple of the copies per pass. The last two need an early exit from the middle of a pass.
- Contrast: Software pipelining, which gets a similar benefit by rearranging one copy of the body.

### Offset adjustment
The change a compiler makes to a memory instruction's displacement when it moves a pointer update above that instruction, so the instruction still addresses the same location.
- Example: with `ADDI R1, R1, 4` moved above the store, `SW R2, 0(R1)` becomes `SW R2, -4(R1)`; with a decrement of 8, offsets 0 and -4 become 8 and 4.

### Perfect branch prediction (L10)
See Perfect branch prediction (L06).

### Predicate
A condition value attached to an instruction that decides whether its result is kept. In if-converted code, instructions of the `if` block carry predicate `p` and those of the `else` block carry `!p`; all of them execute, and the results of the false-predicate ones are discarded.

### Read after write (RAW) (L10)
See Read after write (RAW) (L03).

### Register renaming (L10)
See Register renaming (L06).

### Return value register (RV)
The register a calling convention uses to carry a function's result back to the caller.
- Example: `ADD RV, A0, A1` leaves the sum in RV; after inlining, RV becomes an ordinary register such as R5.

### Software pipelining
A compiler technique that schedules a loop as a pipeline of stages (load, compute, store), so that in a steady-state pass different stages belong to different iterations. The dependences within each iteration remain but are spaced far enough apart that their latencies stop causing stalls.
- Example: a steady-state pass stores the result of iteration i, adds for iteration i+1 and loads for iteration i+2.
- Contrast: Loop unrolling gets a similar effect by copying the body; software pipelining rearranges one copy, so the code stays close to its original size.

### Stall (L10)
See Stall (L03).

### Static code size
The number of instructions the program occupies in memory, independent of how many times each runs. Code bloat refers to growth in this size.
- Contrast: Dynamic instruction count, the number of instructions executed.

### Steady state
The repeating pattern of a loop's execution once start-up effects are over, used to compute cycles per iteration and CPI. Totals computed from it ignore start-up and drain, which change them by a cycle or two.
- Example: in the original array loop on the 4-issue machine, the first LW sits in a cycle of its own, but each later iteration starts every 3 cycles.

### Trace
The common path through a stretch of branchy code, which trace scheduling merges into one block.

### Trace scheduling
An extension of if conversion to code with many branches: the compiler picks the common path (the trace), combines it into one block with the branches between its pieces removed, and schedules instructions freely across the whole block. Checks inserted into the trace send control to fix-up code when execution leaves the common path.
- Contrast: If conversion, which predicates a single branch and keeps both paths.
- Bet: the common path is common enough that occasional fix-up costs less than scheduling around every branch.
- Leaving the trace costs twice: the off-trace code is not scheduled as well as the trace, and the compensation code runs first. The next block of the common path must also run again outside the trace, because the trace's copy of it was interleaved with earlier blocks, before control jumps to the code after the trace.

### Tree height reduction
A compiler technique that regroups a chain of operations into independent sub-expressions, making the expression tree shorter and wider so the sub-expressions can execute in parallel. It is legal only when the result is unchanged, which requires associativity.
- Example: `R8 = R2 + R3 + R4 + R5` computed as `(R2 + R3) + (R4 + R5)`, with R7 holding the second partial sum, takes 2 cycles instead of 3 on a processor that can execute at least two instructions per cycle; a one-instruction-per-cycle machine still needs 3.
- Example: `R1 + R2 - R3 + R4 - R5 + R6 - R7` becomes `((R1 + R2) + (R4 + R6)) - ((R3 + R5) + R7)`, raising ILP from 1 to 2.
- Caveat: reusing a register for partial sums can create WAR and WAW hazards; it needs hardware renaming or a separate register.

### Unroll level
The number of times a loop has been unrolled. A loop unrolled n times holds n + 1 copies of the original work per pass; the original loop is unrolled zero times.
- Example: for 1000 elements, unroll level 1 gives 2 copies and 500 passes, level 3 gives 4 copies and 250 passes; level 2 gives 3 copies, and 1000 is not a multiple of 3.

### Write after read (WAR) (L10)
See Write after read (WAR) (L03).

### Write after write (WAW) (L10)
See Write after write (WAW) (L03).

## L11 VLIW

### Backward compatibility (VLIW)
The ability of a new VLIW processor to run binaries compiled for an older one. VLIW code bakes the old machine's issue width into the program: the compiler only guaranteed independence within one instruction, not between consecutive instructions.
- Example: an old machine issues one 64-bit, 2-operation instruction per cycle. A new machine that issues two such instructions per cycle must check for dependencies between them (instruction 2 may read R1 written by instruction 1), which makes it a superscalar, not a VLIW processor.
- On dependent code the hardware check forces the instructions into separate cycles, so throughput falls back to the old machine's.
- Contrast: Recompilation, which keeps the hardware simple but means old binaries no longer run unchanged.

### Branch hints
A VLIW ISA feature in which the compiler records which way it expects a branch to go, so the hardware branch predictor can use that expectation.

### Code bloat (L11)
See Code bloat (L10).

### Digital signal processor (DSP)
A specialized processor for workloads full of floating-point arithmetic in small, regular, predictable loops with many iterations. VLIW suits DSPs well because the compiler can schedule such loops and fill the instruction slots.
- DSPs on VLIW deliver excellent performance and high energy efficiency, since little power goes to finding dependencies.
- Contrast: Itanium, a general-purpose VLIW processor that did poorly on irregular code.

### Energy efficiency (VLIW)
A VLIW strength: all else equal, the hardware does less work per executed instruction than a comparable OoO core, because it does no look-ahead, dependency detection or reordering, so it spends less energy per instruction.

### Explicitly parallel processor
A processor family related to VLIW in which the instruction stream states which operations may execute together, so the hardware does not search for ILP. Intel's Itanium is an example.

### If conversion (L11)
See If conversion (L05).

### In-order superscalar processor
A superscalar processor that examines exactly the next N instructions in program order and issues the independent ones together. Its hardware cost is moderate, but it needs the compiler to reorder code so each group of N is independent, or its IPC falls well below an OoO core's.
- Contrast: OoO superscalar processor, which looks far beyond the next N instructions and tolerates naive code.

### Instruction compaction
A VLIW ISA feature that packs operations from several logical groups into one instruction word, using stop bits to mark where each group of independent operations ends. It shrinks the encoding without changing the schedule.
- Example: OP1 alone, then OP2 and OP3 together, takes two 4-slot words (8 slots, 5 NOPs) uncompacted; compacted it is `OP1 [stop] OP2 OP3 [stop] (next operation)`, 3 operations in 3 slots plus stop bits, with the fourth slot free for the first operation of the next group, so no NOP is needed and the same schedule takes about half the space.

### Instruction window (L11)
See Instruction window (L07).

### Instruction-level parallelism (ILP) (L11)
See Instruction-level parallelism (ILP) (L06).

### Inter-instruction dependency check
Hardware that compares instructions issued in the same cycle to detect dependencies between them. A superscalar processor has it; a VLIW processor exists to avoid it, since the compiler guarantees independence within each instruction.

### Irregular application
Code that makes many decisions or chases pointers, so a compiler struggles to analyze and schedule it statically. Examples are decision-heavy artificial intelligence (AI) applications and programs that work on pointers or pointer-intensive data structures. It is a major VLIW weakness.
- Contrast: Regular code.

### Issue width (L11)
See Issue width (L06).

### Itanium
Intel's general-purpose VLIW (explicitly parallel) processor line, cited as an example of how not to build a VLIW machine. Its ISA added many features to help the compiler, and those features produced hardware that is probably the most complicated Intel has ever built, cancelling VLIW's promised hardware simplicity.
- It still depended on the compiler and still did poorly on irregular code.
- Contrast: Digital signal processor (DSP), where VLIW succeeds.

### Many architectural registers
A VLIW ISA feature: a large register file visible to the compiler. Software scheduling optimizations such as reordering and renaming consume extra registers.

### No-operation (NOP)
An operation that does nothing, used to fill VLIW instruction slots the compiler cannot fill with independent work. NOP padding is the cause of code bloat.

### Non-uniform latency
A VLIW weakness: operation latencies are not always the same, but a static schedule must assume one latency per operation. A load is typically scheduled as a cache hit; a miss takes far longer than planned and the schedule no longer matches reality.
- Contrast: an OoO core adapts to such surprises at run time.
- Example: counting linked-list elements ranks last of three for VLIW suitability, because nearly every step is a pointer load that may hit or miss, and cache misses greatly disturb the schedule.

### Normal opcodes
The ordinary arithmetic, load/store and branch operations of a conventional ISA, which a VLIW ISA provides as the operations packed inside each long instruction.

### Operation (VLIW)
One slot's worth of work inside a VLIW instruction, roughly equal to one ordinary instruction on a comparable superscalar machine.

### Out-of-order (OoO) superscalar processor
A superscalar processor that looks far ahead, at many more than N instructions, to find independent work at run time. It has the highest hardware cost of the three designs compared and does not require compiler help, though the compiler can help.
- Contrast: VLIW, which does no look-ahead and depends entirely on the compiler.

### Predication (L11)
See Predication (L05).

### Recompilation (VLIW)
Recompiling a program for a wider VLIW machine so the compiler can reschedule operations and resolve dependencies itself. This is the VLIW remedy for a wider machine; it keeps the hardware simple but gives up running old binaries unchanged.

### Regular code
Code whose behavior the compiler can analyze ahead of time, with predictable control flow and memory access, such as loops, array traversals and matrix multiplication. VLIW performs well on it.
- Example: adding many numbers is the best VLIW fit: the compiler can unroll the loop and split the running sum into partial sums to fill most slots.
- Contrast: Irregular application.

### Static scheduling
Choosing the order and grouping of operations at compile time rather than at run time. In VLIW the compiler schedules once, can take as long as it likes, and the cost never appears in run time; an OoO core schedules during execution, so its scheduling work is part of execution time.

### Stop bit
A marker in a compacted VLIW instruction stream that ends a group of independent operations. The hardware issues operations up to a stop bit together, then starts the next group.

### Superscalar processor (L11)
See Superscalar processor (L06).

### Very long instruction word (VLIW)
A processor design in which each instruction is one wide word bundling several operations that execute together. The hardware does not look for ILP; it executes operations in the order and grouping the compiler chose, so parallelism discovery moves from hardware to software.
- Good: the compiler schedules once with ample time, simpler hardware, energy efficiency, and strong results on loops and regular code.
- Bad: non-uniform latencies (cache misses), irregular applications, and code bloat.
- It has the lowest hardware cost per unit of work, but only when the compiler finds that work.

### VLIW program size
The size of a program compiled for VLIW relative to a superscalar version, which ranges from 1x (every slot filled) to Nx (every operation dependent, with N-1 NOPs per instruction) without compaction.
- Example: a 4000-byte program of 32-bit superscalar instructions is 1000 operations. With 128-bit, 4-operation VLIW instructions it takes 250 instructions (4000 bytes) in the best case and 1000 instructions (16000 bytes) in the worst.

## L12 Cache Review

### Average memory access time (AMAT)
The memory access time seen by the processor, averaged over all accesses. Lower is better; the ideal is 0.
- Formula: `AMAT = Hit Time + Miss Rate * Miss Penalty`
- Formula: equivalently `AMAT = (1 - Miss Rate) * Hit Time + Miss Rate * Miss Time`, a weighted average of hit and miss times.
- The first form is the usual one because it matches the hardware: every access pays the hit time, and only misses also pay the miss penalty.
- (L14) The average time per memory access, used as the yardstick for cache optimizations. Its three inputs give the three levers: reduce hit time, reduce miss rate, reduce miss penalty.
  - Formula: `AMAT = hit time + miss rate x miss penalty`.
  - Multilevel: the miss penalty of each level is the AMAT of the next level, `L1 miss penalty = L2 hit time + L2 miss rate x L2 miss penalty`, down to the last level cache, whose miss penalty is the memory latency.
  - A change helps only if it does not push another term up by more than it saves.
- Also in: L14.

### Block
The unit of memory content that a cache fetches and stores as a whole; a miss brings in a whole block, not one byte. Memory is viewed as an array of locations divided into blocks.
- Contrast: cache line, the slot in the cache that holds a block. The block is the contents, the line is the container.

### Block alignment
The rule that a block may start only at an address that is a multiple of the block size, so 64-byte blocks cover bytes 0 to 63, 64 to 127, and so on. Every byte then belongs to exactly one block.
- Without alignment, overlapping blocks would let one byte sit in many lines, so a lookup would have no single place to check, and a write would have to update every copy.
- Because blocks are aligned, the offset bits of a block's first byte are always 0, so a tag never needs to store them.

### Block number
The high bits of an address, above the block offset, that identify which block is wanted. With A address bits and N offset bits it has A - N bits.
- Example: 32-bit addresses and 16-byte blocks give a 28-bit block number in bits 4 to 31.
- In direct-mapped and set-associative caches it splits further into index (low bits) and tag (high bits).

### Block offset
The low bits of an address that select a byte within a block. A block of 2^N bytes needs N offset bits.
- Formula: offset bits = log2(block size).
- Example: 32-byte blocks and address `1111 0000 1010 0101` give offset `00101` (byte 5) and block number `11110000101`.
- The offset never helps identify the block; it only picks bytes once the line is found.

### Block size
The number of data bytes in each cache entry; line size equals block size. Typical L1 caches use 32 to 128 bytes.
- Too small (such as 1 byte): a word access spans several entries and no spatial locality is exploited.
- Too large (such as 1 KB): each miss brings in data that goes unused when spatial locality is weak, and few lines fit in the cache.
- A good block size is a power of 2, so splitting an address into block number and offset is dropping bits rather than dividing.
- (L14) The number of bytes fetched into the cache on a miss. Larger blocks lower the miss rate when spatial locality is good, because neighbouring words arrive with the first fetch. With poor spatial locality the unused words waste capacity, evict useful blocks and raise capacity misses.
  - Miss rate against block size is U-shaped; the lecture's optimum is 64 bytes for a 4 KB cache and 256 bytes for a 256 KB cache, since a larger cache can absorb more unused words.
  - Larger blocks can reduce all three Cs given enough spatial locality: compulsory misses nearly always fall, capacity misses usually fall, conflict misses fall or stay about the same.
- Also in: L14.

### Cache (L12)
See Cache (L01).

### Cache hit (L12)
See Cache hit (L01).

### Cache line
A slot in the cache that can hold one block, together with its metadata (valid bit, tag, and where needed a dirty bit and LRU counter). Line size equals block size.
- Contrast: block, the memory content placed in a line.

### Cache miss (L12)
See Cache miss (L01).

### Cold cache
A cache at program start that holds no useful data, so the program takes a run of misses while the cache warms up. After that, locality keeps most accesses hitting.

### Conflict
The situation where blocks that map to the same line (or set) keep evicting each other while other lines sit idle, raising the miss rate.
- Example: in a direct-mapped cache, blocks A and B mapping to the same line with access pattern A B A B miss on every access.
- Two addresses conflict when they have the same index but are different blocks.
- Set-associative caches reduce conflicts by letting several blocks with the same index stay resident at once.

### Direct-mapped cache
A cache in which each memory block may occupy exactly one line, chosen by the index bits (block number mod number of lines). A lookup checks only that line.
- Address split, low to high: block offset, index (log2(number of lines) bits), tag.
- Upsides: low hit time, one comparator, low energy per access.
- Downside: conflicts raise the miss rate, since a block has nowhere else to go.
- No replacement policy or LRU counter is needed, because the victim is never a choice.
- Contrast: fully associative cache, where a block may go in any line. Direct-mapped is set-associative with N = 1.

### Dirty bit
A per-block bit in a write-back cache that records whether the block has been written since it was brought in from memory. 0 = clean, 1 = dirty.
- On replacement, a dirty block must be written to memory first; a clean block is simply replaced.
- Without it, a write-back cache would have to write back every replaced block, including read-only data.
- A write hit sets it to 1 without checking it first.
- (L19) Written D: a per-block cache bit set when the cache writes the block without updating memory; memory is written only when the dirty block is replaced. In a coherent cache it also means this cache owns the eventual memory write and supplies the block to other caches that request it.
  - In write-update it removes memory as the bottleneck: after any number of writes, memory is written once, on replacement.
  - Responsibility moves with the last write: when another cache writes the block, the old holder clears D and the writer sets it.
  - Contrast: write-through, where every write also goes to memory.
- Also in: L19.

### First in, first out (FIFO) (L12)
See First in, first out (FIFO) (L08).

### Fully associative cache
A cache in which any block may go in any line. The whole cache is one set, so the address has only an offset and a tag, with no index bits, and a lookup compares the tag against every line.
- The offset is still log2(block size); nothing in the address selects a line.
- Contrast: direct-mapped cache, where a block has exactly one possible line. Fully associative is set-associative with N = total lines.

### Hit rate
The fraction of accesses that hit, equal to 1 - miss rate. In a well-designed cache it is much larger than the miss rate and close to 1.
- Example: typical L1 caches hit about 90% of the time.

### Hit time
How quickly the cache returns data on a hit. Every access pays it, since the cache is checked first.
- A small, fast cache lowers it; a larger or smarter cache raises it.
- Typical L1 hit time is 1 to 3 cycles.
- A good cache needs hit time well below miss time.
- (L14) The time to serve an access that hits in the cache. Every access pays it, so it is the first term of AMAT.
  - Simple reductions (smaller cache, lower associativity) raise the miss rate.
  - Cheaper reductions: pipelined caches, overlapping the cache lookup with the TLB (VIPT), way prediction, and replacement policies with less per-hit work (NMRU, PLRU).
  - In a non-pipelined cache, effective `Hit Time = Actual Hit + Wait Time`, where Wait Time is time queued behind a previous access.
- Also in: L14.

### Index
The address bits directly above the block offset, the low bits of the block number, that select which set (or line, in a direct-mapped cache) to search.
- Formula: index bits = log2(number of sets).
- A fully associative cache has one set and therefore 0 index bits.
- The tag omits the index bits, since the set a block sits in already implies them.

### Least recently used (LRU)
A replacement policy that ejects the block unused for the longest time. It follows locality: a block used recently is likely to be used again soon.
- True LRU is hard to build cheaply, so designs often approximate it (see NMRU).
- Contrast: ejecting the most recently used block, which would be the worst choice.
- (L14) A replacement policy that evicts the block in the set that was used longest ago. It gives a low miss rate but keeps an ordering counter per line and must check and possibly update the counters on every hit, which costs power and hit time.
  - On a hit, the accessed line becomes the MRU value and every line above its old value drops by one; in an n-way set one hit can change up to n counters.
  - Example: a 4-way set with counters W 0, X 1, Y 2, Z 3; a hit on W changes all 4 counters, a hit on Y changes 2, a hit on Z changes none but still reads all 4.
  - Storage: n counters of log2(n) bits per set, for example 8 bits for 4 ways and 24 bits for 8 ways.
- Also in: L14.

### Level 1 cache (L1)
The cache that directly services the processor's reads and writes. On an L1 miss the processor tries the next-level cache before main memory.
- Typical values: 16 KB to 64 KB, about 90% hit rate, 1 to 3 cycle hit time, against hundreds of cycles for main memory.

### Locality principle
The observation that things that will happen soon are likely to be close to things that just happened, so past behavior predicts near-future behavior. Caches apply it to memory references, as branch predictors apply it to branch outcomes.
- Example: if it rained 3 times today it will probably rain again today. New Year's Eve yesterday is anti-locality: it guarantees today is not New Year's Eve.

### LRU counter
A per-line counter, with values 0 to N-1 in an N-way set, that ranks the lines of a set by recency to implement LRU. The values stay distinct; counter 0 marks the LRU line, which is the victim on a miss.
- Update on an access to a line with counter c: decrement every counter greater than c, then set the accessed line's counter to N-1. A miss counts as an access to the victim (c = 0).
- Cost: N counters of log2(N) bits per set, such as four 2-bit counters for 4-way.
- Energy: up to N counter changes per access (on a miss or a hit to the LRU line), none on a hit to the MRU line; updates happen on most accesses.

### Miss penalty
The extra cost of each miss, in effect the main-memory access time, tens to hundreds of cycles. The cache design can do little to lower it.
- Formula: `Miss Penalty = Miss Time - Hit Time`.
- (L14) The extra cost of one miss: the time to fetch the block from the next level. It is the third lever on AMAT, reduced by overlapping misses in non-blocking caches and by cache hierarchies.
  - In a hierarchy, `L1 miss penalty = L2 hit time + L2 miss rate x L2 miss penalty`.
  - Difference: L12 treats the miss penalty as the main-memory access time, which cache design can do little about; L14 measures it to the next level and reduces it with non-blocking caches and cache hierarchies.
- Also in: L14.

### Miss rate
The fraction of accesses that miss. A larger cache (holds more) or a smarter one (better at choosing what to keep) lowers it.
- Hit time and miss rate pull against each other: a small, fast cache has a good hit time and a worse miss rate.
- (L14) How often accesses miss: misses divided by accesses, equal to 1 - hit rate. It is the second lever on AMAT, reduced by larger blocks, prefetching and loop interchange, and classified by the three Cs.
- Also in: L14.

### Miss time
The total time of an access that misses: the cache is checked first, then memory.
- Formula: `Miss Time = Hit Time + Miss Penalty`.
- With a hit time of 0, miss time would equal miss penalty.

### Most recently used (MRU)
The block in a set accessed most recently; in LRU counter terms, the line whose counter is N-1. It is the block most likely producing hits, so ejecting it is the worst replacement choice.

### No-write-allocate
An allocate policy in which a write miss goes to memory and leaves the cache alone; blocks are brought in on read misses only.
- Contrast: write-allocate, which brings the block in on a write miss.

### Not most recently used (NMRU)
An LRU approximation that tracks only the most recently used block (or few blocks) and picks the victim at random from the others, without ordering every block.
- (L14) A replacement policy that tracks only the most recently used line in each set and, on replacement, evicts any other line, for example at random. Its hit rate is slightly below LRU, and a hit updates at most one small pointer, so hit time can drop.
  - Storage: one log2(n)-bit MRU pointer per set, against n counters of log2(n) bits for LRU (2 bits against 8 for a 4-way set).
  - Weakness: it knows nothing about the order of the non-MRU lines, so the second-most-recently used line can be evicted early.
  - Example: a 4-line fully associative NMRU cache on `A A B A C A D A E A A A A B` takes 5 or 6 misses, depending on whether E evicts B.
- Also in: L14.

### Random replacement
A replacement policy that ejects a randomly chosen block from the set.
- (L14) A replacement policy that evicts a randomly chosen block and keeps no state. Hits need no update and stay fast, but the miss rate is higher, since the victim is often a block about to be reused.
- Also in: L14.

### Replacement policy
The rule that picks which block leaves a full set when a miss brings in a new block.
- Examples: random, FIFO, LRU, NMRU.

### Set
A group of cache lines selected by the index bits. A block whose index names a set may occupy any line in that set.
- Formula: number of sets = number of lines / N for an N-way cache.

### Set-associative cache
A cache (N-way set-associative) whose lines are split into sets of N lines; the index bits choose the set and the block may occupy any of its N lines. "N-way" counts lines per set, not sets.
- Address split, low to high: offset (log2(block size)), index (log2(number of sets)), tag (the remaining bits).
- Fewer conflicts than direct-mapped, at the cost of comparing N tags per lookup, which adds hit time, comparators and energy.
- Direct-mapped (N = 1) and fully associative (N = total lines) are its two extremes; in practice N is small, typically 2, 4 or 8.
- Example: a 4 KB, 4-way cache with 64-byte lines and 64-bit addresses has 16 sets, 6 offset bits (0 to 5), 4 index bits (6 to 9) and a 54-bit tag (10 to 63).

### Spatial locality
The tendency, after an access to address `x`, to access addresses near `x` soon.
- Example: in `for (j = 0; j < 1000; j++) sum = sum + arr[j];` the elements of `arr` have spatial locality, since each iteration reads the neighbor of the previous one.
- Caches exploit it by fetching a whole block on a miss.
- Contrast: temporal locality, reuse of the same address.

### Tag (cache)
The value stored with each cache line that records which block currently occupies it. A lookup compares the address's tag region against the stored tags to decide a hit.
- In a fully associative cache the tag is the whole block number; in direct-mapped and set-associative caches it is the block number minus the index bits.
- Formula: tag bits = address bits - offset bits - index bits.
- A tag always contains block-number bits and never offset bits.

### Temporal locality
The tendency, after an access to address `x`, to access the same address `x` again soon.
- Example: in `for (j = 0; j < 1000; j++) sum = sum + arr[j];` the variables `j` and `sum` have temporal locality; each element of `arr` is read once and has none.
- Contrast: spatial locality, access to nearby addresses.

### Valid bit
A per-line state bit that says whether the line's tag and data are meaningful. All valid bits are cleared to 0 at power-on and a line's bit is set to 1 when it is filled.
- Without it, leftover tag values at power-on would match real addresses and return garbage data.
- With V = 0, a matching tag still counts as a miss.
- It saves work: tags and data need no initialization, and invalidating a line only clears its V.

### Write policy
The pair of choices a cache makes about writes: whether a write miss allocates the block (write-allocate or no-write-allocate), and where a write hit goes (write-through or write-back).
- Example: a common combination is write-back with write-allocate.

### Write-allocate
An allocate policy that brings the written block into the cache on a write miss. Most modern caches use it, because data just written tends to be read soon, and allocating turns those reads into hits.
- A write-back cache should also be write-allocate; otherwise every write after a write miss would miss again and go to memory.
- Contrast: no-write-allocate.

### Write-back
A write-hit policy that writes only to the cache and updates memory when the block is replaced. Until then the cache holds the only current copy. It is the far more common choice, since a block written many times costs one memory write at replacement.
- It needs a dirty bit per block to avoid writing back clean blocks.
- Contrast: write-through.

### Write-through
A write-hit policy that sends every write to main memory immediately, as well as to the cache. It is unpopular because writes have strong locality and it floods memory with write traffic.
- Contrast: write-back.

## L13 Virtual Memory

### Address space regions
The regions a program organizes its virtual address space into: system (reserved), code (instructions), data (static data), heap and stack. Code, data and heap sit at low addresses, the stack at high addresses, with a large unused gap between heap and stack.
- Example: every program places its code region at the same virtual addresses, yet each needs different instructions there; virtual memory resolves the conflict.

### Flat page table
A page table with one entry for every page of the entire virtual address space, indexed directly by the virtual page number. It includes entries for pages the program never touches, so its size tracks the address space, not the memory in use.
- Formula: size = (virtual memory / page size) x entry size.
- Example: 32-bit VAs, 4 KB pages, 4-byte entries: 2^20 entries x 4 bytes = 4 MB per process.
- Example: 64-bit VAs, 4 KB pages, 4-byte entries: 2^52 entries x 4 bytes = 2^54 bytes = 16 PB per process, which no machine can hold.
- Contrast: Multi-level page table, whose size tracks the memory the program uses.

### Frame
A page-sized slot of physical memory that can hold one page. Physical memory is divided into frames just as virtual memory is divided into pages.
- Formula: number of frames = physical memory / page size.
- Example: 2 GB / 4 KB = 2^31 / 2^12 = 2^19 frames.
- Contrast: Page, the matching chunk of virtual memory. Frames act like cache lines and pages like memory blocks.

### Frame number
The number of the physical frame that holds a page, stored in the page table entry. Concatenated with the page offset it forms the physical address.
- Formula: PA = frame number x page size + offset.
- Example: frame 0x00152 with offset 0x08B gives PA 0x0015208B.

### Hardware TLB miss handling
TLB miss handling in which the processor walks the page table itself and fills the TLB with no OS involvement, much as it handles a cache miss.
- The page tables must be in a hardware-readable form: flat or multi-level.
- Needs extra hardware to read the table and step through its levels; that hardware is cheap by modern standards.
- Faster than software handling; used by most high-performance processors, such as x86.
- Contrast: Software TLB miss handling.

### Heap
The region of the address space holding data allocated at run time, for example with `malloc()`. It sits above the code and data regions and grows toward larger addresses, toward the stack.

### Inner page number
The low bits of the page number in a two-level page table. They index the inner page table selected by the outer entry, and that entry holds the frame number.
- Contrast: Outer page number, which picks the inner table rather than the entry within it.

### Inner page table
A second-level table in a two-level page table. It is reached through an outer page table entry and holds frame numbers. An inner table is allocated only if its outer entry covers memory the program uses; a partly filled inner table costs the same as a full one.

### Internal fragmentation
Memory allocated to an application but unused because the OS allocates only whole pages: when a request is not a multiple of the page size, the tail of the last page holds nothing. It is waste inside an allocation, as opposed to gaps between allocations.
- The waste is real physical memory; when the page is evicted, the unused part goes to disk too.
- Larger pages mean more internal fragmentation: with 4 KB pages a request wastes at most just under 4 KB, with 1 MB pages just under 1 MB.

### Multi-level page table
A page table organized as a tree: the page number is split into several fields, each indexing a table at one level, with the last level holding the frame number. Tables are allocated only for parts of the address space in use, so total size is proportional to the memory the program uses, and the scheme works for 64-bit addresses.
- Each level is still a direct array lookup on bits of the VA, which hardware does cheaply.
- If every inner table existed, it would be larger than a flat table; the saving comes from invalid upper entries whose subtrees are never allocated.
- Example: 64-bit VAs, 64 KB pages, 8-byte PTEs, 4 levels of 12 bits each, program using 4 GB from address 0: 1 + 1 + 1 + 16 = 19 tables of 32 KB = 608 KB, against 2 PB for a flat table.
- Modern processors typically use at least three levels.
- Contrast: Flat page table.

### One-to-one mapping
The property of physical addresses that a given physical address always reaches the same location and a given location always has the same physical address.
- Contrast: virtual addresses are not one-to-one: one VA can reach different locations in different programs, and different VAs can reach one location.

### Outer page number
The high bits of the page number in a two-level page table. They index the outer page table, whose entry points to an inner page table.
- Example: 32-bit VA, 4 KB pages, 1024-entry tables: outer bits 31 to 22, inner bits 21 to 12, offset bits 11 to 0.
- Contrast: Inner page number.

### Outer page table
The top-level table of a two-level page table, always allocated in full. Each entry points to an inner page table, or is marked invalid if no page in the range it covers is in use, in which case its inner table is never allocated.
- Example: 1024 entries x 8 bytes = 8 KB; for a program using one region at each end of a 32-bit space, only 2 of the 1024 entries are valid.

### Page
A fixed-size, aligned chunk of virtual memory, the unit in which virtual memory is mapped to physical memory. Mapping per page instead of per byte keeps the mapping table far smaller than the memory it maps.
- Example: with 4 KB pages, Page 0 covers 0 KB to 4 KB, Page 1 covers 4 KB to 8 KB.
- Contrast: Frame, the matching slot of physical memory.

### Page offset
The low bits of a virtual address, giving the location inside the page. It is copied unchanged from the VA into the PA.
- Formula: offset bits = log2(page size).
- Example: 4 KB = 2^12 bytes, so 12 offset bits.

### Page out
Moving a page from physical memory to disk when physical memory cannot hold all pages in use. A page on disk must be copied back into a frame before the processor can load or store it; the lecture does not cover how that copy is triggered.
- Disk-resident pages are still part of the program's virtual memory; they just have no frame.

### Page size
The size of a page, a processor design parameter that trades page table size against internal fragmentation. Practical sizes range from a few KB to a few MB.
- Smaller pages: less internal fragmentation, larger page tables (in particular the innermost tables).
- Larger pages: smaller innermost tables, more internal fragmentation.
- Example: x86 typically uses 4 KB pages. Memories are now much larger, so internal fragmentation even with 1 MB pages is small compared with total memory, and a processor designed today would probably use pages closer to 1 MB than 4 KB.

### Page table
The per-process structure, set up by the OS, that records which frame holds each page of the process. Indexed by the virtual page number. Because each process has its own page table, the same VA in two processes can reach different physical locations.
- Formula: entries (flat) = virtual memory / page size; it depends on virtual memory, not physical memory.
- Example: 4 GB virtual, 4 KB pages: 2^20 entries per process.

### Page table entry (PTE)
One entry of a page table: a physical frame number plus extra bits saying whether and how the page may be accessed, such as protection bits and a present bit. An entry is about the size of a physical address.
- Example: 32-bit physical addresses give 4-byte entries; 64-bit give 8-byte entries.
- The entry size follows the largest physical address the design supports, not the memory installed, so modules can be added later without changing the page table format.
- Formula: PTE address = page table base address + page number x entry size.

### Page table walk
Reading the page table, one PTE per level, to translate a VA. Each level computes a PTE address, reads the PTE, and uses it to find the next level's table or, at the last level, the frame. Without a TLB every load and store pays it.
- Example: 3-level table, 10-cycle memory, PTEs not cached: 30 of a load's 33 cycles go to the walk; with PTEs cached at a 90% hit rate the walk costs 6 cycles and the load 9.

### Physical address (PA)
An address in physical memory, the kind memory is actually accessed with. Formed from the frame number and the page offset.
- Contrast: Virtual address, the kind programs generate.

### Physical memory
The address space of the memory modules actually installed, the memory the processor's loads and stores ultimately reach. It is usually much smaller than what the running programs could address together.
- Example: 4 GB installed, against 2^64 bytes (16 EB) of virtual address space per process on a 64-bit machine.

### Shared page
A page of two processes that the OS maps to the same frame, so reads and writes by either process reach the same physical bytes. The two virtual page numbers need not match.
- Example: Process 1 Page 1 and Process 2 Page 1 both map to Frame 2.

### Software TLB miss handling
TLB miss handling in which the OS runs a small routine that finds the translation and writes it into the TLB. The hardware never reads the page table, so the OS can store translations in any form, such as a table, binary tree or hash table.
- Needs less hardware but is slower; used by some embedded processors, whose simpler workloads also miss in the TLB less often.
- Contrast: Hardware TLB miss handling.

### Stack
The region of the address space at high addresses, growing toward smaller addresses, so heap and stack grow toward each other. The programmer pushes onto it without tracking the room left.

### TLB miss
A lookup whose translation is not in the TLB. The translation is found by walking the page table or tables and then inserted into the TLB, so later accesses to the same page can hit. Either the OS or the processor can do this.

### Translation look-aside buffer (TLB)
A small, fast cache inside the processor that holds only virtual-to-physical translations. A load or store forms the VA, looks up the TLB, then accesses the cache with the PA; when both hit, this takes one to two cycles.
- One translation covers a whole page, so a few entries cover much data: 16 KB of data in 4 KB pages needs only 4 TLB entries.
- It stores only the final frame number, so a lookup costs 1 access however many levels the page table has, against one cache access per level when PTEs are read through the data cache.
- Fully associative or highly set-associative; a direct-mapped TLB is unusual, since its small size already makes it fast.
- Typical size 64 to 512 entries. To match the cache's hit rate it must cover more memory than the cache holds, because each cached block may sit in its own page.
- Example: 32 KB cache, 64-byte blocks, 4 KB pages: between 32 KB / 4 KB = 8 and 32 KB / 64 B = 512 entries.
- (L14) A small, fast structure that translates a virtual page number into a physical frame number and also holds each page's read, write and execute (RWX) permissions. Where it sits relative to the cache lookup determines how much it adds to hit time.
  - Contrast: PIPT puts it in series with the cache; VIPT runs it in parallel; VIVT needs it for the address only on a miss but still reads it for permissions.
- Also in: L14.

### Two-level page table
A multi-level page table with two levels: the page number splits into an outer page number, indexing an outer table, and an inner page number, indexing an inner table that holds the frame number.
- Formula: total size = outer table size + (inner tables used) x (inner table size), with one inner table per distinct outer-bit value in the used address ranges.
- Example: 32-bit VA, 4 KB pages, 1024-entry tables, 8-byte entries, used regions 0x00000000 to 0x00010000 and 0xFFFF0000 to 0xFFFFFFFF: 8 KB + 2 x 8 KB = 24 KB, against 8 MB flat.
- Example: toy 8-bit VA with 2 + 2 page-number bits and 4-bit offset: all inner tables present gives 16 + 4 = 20 entries, more than the 16 of a flat table.

### Two-level TLB
A TLB arrangement with a small L1 TLB (about 1 cycle) backed by a larger L2 TLB (several thousand entries, several cycles), checked only on an L1 miss. Used when the target hit rate needs more entries than a single fast TLB can hold.
- Example: 1 MB page-aligned array swept 10 times byte by byte, 4 KB pages, 128-entry direct-mapped L1, 1024-entry direct-mapped L2: 256 pages; L1 has 10,483,200 hits and 2560 misses (pages i and i + 128 conflict); L2 has 2304 hits and 256 misses (misses only in the first sweep).

### Virtual address (VA)
An address a program generates in its own virtual address space. It splits into a virtual page number (high bits) and a page offset (low bits).
- Contrast: Physical address.

### Virtual memory
The large address space each program sees, for example 2^64 bytes on a 64-bit machine, of which only a small fraction exists as physical memory at any moment. It lets each program keep a private, oversized view while the hardware supplies a smaller, shared physical memory, and decouples the address space size from the memory installed.
- Example: 16 applications with 4 GB address spaces can run on 4 GB, 16 GB or 64 GB of physical memory.
- Unlike a cache, whose blocks all exist in main memory, virtual memory is only perceived to exist; most of it is never backed until used.

### Virtual page number (VPN)
The high bits of a virtual address, naming which page of the process is meant. It indexes the page table and is the only part of the VA that is translated.
- Example: VA 0xFC51908B with 4 KB pages: VPN 0xFC519, offset 0x08B.

### Virtual-to-physical translation
Converting a VA to a PA on every load and store: take the low bits as the offset, use the VPN to index the process's page table, read the frame number from the entry, and concatenate it with the unchanged offset.
- Example: VA 0xFC51908B, VPN 0xFC519 maps to frame 0x00152, PA 0x0015208B.
- Example: 16-bit VA 0xF0F0, 4-entry table: VPN 11 gives entry 0x17, offset 0x30F0, PA 0x5F0F0.

## L14 Advanced Caches

### Aliasing
The situation where two or more virtual addresses legally refer to the same physical location, usually through `mmap()` mapping the same file region at two virtual pages in the same address space. It is separate from the context-switch problem of virtual caches, since the aliases belong to one process and flushing on a switch does not help. In a virtually indexed cache the aliases can land in different sets, so a write through one alias is not seen by a read through the other.
- Example: A = `0x12345000` and B = `0xABCDE000` map to the same physical data; in a 64 KB direct-mapped VIVT cache with 16-byte blocks they index sets `0x500` and `0xE00`, so `RD B` after `WR A, 16` returns the stale value from memory.
- Result: incorrect execution, not a performance issue. Fixing it in hardware means checking every write for other cached copies, which costs back the latency the virtual cache saved.

### Average memory access time (AMAT) (L14)
See Average memory access time (AMAT) (L12).

### Block size (L14)
See Block size (L12).

### Blocking cache
A cache that cannot start a new miss while an earlier miss is outstanding. A second miss waits for the first to complete, so the two memory latencies are paid back to back. It needs no extra hardware.
- Contrast: non-blocking cache, which sends the second miss to memory immediately.

### Cache hierarchy
A multilevel cache arrangement in which a miss in one level goes to the next, larger and slower level (L2, L3, ...) instead of directly to main memory. It reduces the effective miss penalty of L1.
- Example: with 100-cycle memory, a 16 KB L1 (2 cycles, 90%) alone gives AMAT 12, a 128 KB cache (10 cycles, 97.5%) alone gives 12.5, and the two as L1 plus L2 (L2 local hit rate 75%) give L1 miss penalty 10 + 0.25 x 100 = 35 and AMAT 2 + 0.10 x 35 = 5.5.
- L1 has smaller capacity and lower latency than L2 and sees more accesses; it gives up capacity and associativity to keep hit time low.

### Cache pollution
Prefetched data that is not needed soon occupying a cache slot and possibly evicting a useful block, which causes an extra miss later. It is the cost of a wrong prefetch guess.

### Capacity miss
A miss on a block that was evicted because the cache is too small to hold the working set.
- Test: the miss would still happen in a fully associative cache of the same size.
- Reduced by a larger cache, at the cost of hit time.
- Example: reading an array larger than the cache twice; the second pass misses once per block the array occupies.

### Compulsory miss
A miss on the first access to a block, needed to warm up the cache.
- Test: the miss would still happen in an infinite cache that starts empty.
- Larger blocks reduce it, since the same data spans fewer blocks and so has fewer first touches.

### Conflict miss
A miss on a block that was evicted because its set ran out of ways, a consequence of limited associativity.
- Test: the miss would not happen in a fully associative cache of the same size.
- Reduced by higher associativity or a better replacement policy, both of which tend to raise hit time.

### Correlating prefetcher
A hardware prefetcher that keeps a history table of which block followed which, and on a repeat of a block prefetches the block that followed it last time. It handles any repeating sequence, not only sequential or strided ones.
- Example: after recording "A then B" and "B then C", an access to A prefetches B and an access to B prefetches C.
- Typical use: linked-list traversals, whose nodes are at arbitrary addresses but are visited in the same order each time.

### Exclusion
A rule for a cache hierarchy under which a block present in L1 cannot also be present in L2. It stores more distinct data than inclusion but requires explicit hardware effort.
- Contrast: inclusion, which requires the block to be in L2 too; with no policy, the block may or may not be in L2.

### Global hit rate
The fraction of all processor memory references that do not miss in a given cache. It is the meaning intended when a larger cache is said to have a better hit rate.
- Formula: `Global hit rate = 1 - global miss rate`.
- Example: L2 behind a 90% L1 with a 75% local hit rate has global miss rate 0.10 x 0.25 = 0.025, so global hit rate 97.5%, the same as the cache on its own.
- Contrast: local hit rate, which counts only accesses that reach the cache. For L1 the two are equal.

### Global miss rate
The number of misses in a given cache divided by the number of all memory references the processor makes, including those that never reach this cache.
- Formula: `Global miss rate = (# misses in this cache) / (# all memory references made by the processor)`.
- Example: an L2 that misses 50% of the 10% of references that miss L1 has a global miss rate of 0.10 x 0.50 = 5% and a local miss rate of 50%.

### Half-miss
A miss to a block that already has a fetch in progress, detected because its block address matches an existing MSHR. The cache adds the instruction to that MSHR and sends no new request. In a blocking cache the same access would be a hit, because the first miss would already have filled the block; it is a miss only because the non-blocking cache tries it early.
- Example: reading word 1 of a block (a true miss), then word 2 of the same block (a half-miss).
- Contrast: a true miss matches no MSHR and allocates a new one.

### Hardware prefetching
Prefetching done by the processor or cache without program changes, by watching the access stream and guessing upcoming blocks from a locality pattern.
- Examples: stream buffer (sequential blocks), stride-based prefetcher (fixed distance), correlating prefetcher (repeating sequence).

### Hit time (L14)
See Hit time (L12).

### Hit under miss
A non-blocking cache feature in which accesses that hit are served normally while an earlier miss is outstanding. It needs no special hardware.

### Inclusion
A rule for a cache hierarchy under which every block present in L1 must also be present in L2. It does not hold on its own: L2 sees only L1 misses, so a block hot in L1 looks cold to L2's LRU state and can be evicted from L2 while L1 still holds it.
- Example: with a 2-block L1 and a 4-block L2, both fully associative LRU, the sequence A B A C A D A E makes L2 evict A at the access to E while A stays in L1.
- Benefits: L1 write-backs always hit in L2; with a write-through L1, a write hit in L1 also hits in L2; for coherence, an L2 miss on another processor's request proves the block is not in L1, so L1 need not be probed.
- Contrast: exclusion, which forbids the block being in both.

### Inclusion bit
A per-block bit in L2 that is 1 when the block is also present in L1. L2 does not choose blocks with the bit set as replacement victims, which enforces inclusion.

### Last level cache (LLC)
The lowest level N of an N-level cache hierarchy, whose misses go to main memory. Its miss penalty is the memory access time.
- (L22) The cache level closest to main memory, in current processors usually the L3, shared by all cores. Scaling its capacity roughly with core count catches the extra misses from extra cores on chip, cutting off-chip traffic.
- Also in: L22.

### Least recently used (LRU) (L14)
See Least recently used (LRU) (L12).

### Local hit rate
The hit rate a cache observes over the accesses that actually reach it. For L2 and below it is lower than the global hit rate because the upper levels filter out the high-locality accesses, leaving the miss-prone residue. It depends on the levels above, so it is not a property of the cache alone.
- Formula: `Local hit rate = (# hits in this cache) / (# accesses to this cache)`.
- Example: a 128 KB cache with a 97.5% hit rate alone shows a 75% local hit rate as L2 behind a 16 KB L1.

### Loop interchange
A compiler transformation that swaps the nesting order of two loops so that the inner loop walks memory in layout order. It reduces the miss rate with no hardware support and also suits hardware prefetchers.
- Example: `for i, for j: a[j][i] = 0` touches a new block on nearly every access in a row-major array; swapping to `for j, for i` makes the inner loop sequential, for example one miss per 8 accesses with 8-byte elements and 64-byte blocks.
- Legality: the compiler must prove the swapped loops compute the same result, with no cross-iteration dependences the new order would break; `a[j][i] = a[j-1][i+1] + 1` is illegal to interchange.

### Memory-level parallelism (MLP)
Having several memory accesses in progress at once, so their latencies overlap and the effective miss penalty falls. A non-blocking cache with miss under miss provides it, and each extra MSHR allows one more distinct block in flight.
- (L21) The number of cache misses a core can have outstanding at once. An out-of-order core raises it above 1 by sending a load miss to memory and continuing to an independent load.
  - Example: two independent 100-cycle misses stall for 200 cycles at MLP 1 and about 100 cycles at MLP 2.
  - The simple sequential consistency implementation limits MLP to 1.
- Also in: L21.

### Miss penalty (L14)
See Miss penalty (L12).

### Miss rate (L14)
See Miss rate (L12).

### Miss status handling register (MSHR)
A register in a non-blocking cache that records a block requested from memory by an in-progress miss, plus the instructions waiting on it. It is the hardware needed for miss under miss.
- On a miss the block address is compared with all MSHRs: no match is a true miss (allocate an MSHR, send the request), a match is a half-miss (add the instruction to the existing MSHR).
- When data returns, every recorded instruction is woken and the MSHR is freed.
- Count: 2 MSHRs give a large benefit over a blocking cache, 4 are better, and 16 to 32 still help.

### Miss under miss
A non-blocking cache feature in which a later access that misses is sent to memory immediately, without waiting for an earlier outstanding miss, so the latencies overlap. It requires MSHRs.
- No benefit when the application always hits, or when misses are so far apart (for example every 1000 instructions) that the ROB fills before the next miss is reached.

### Misses per 1000 instructions (MPKI)
A metric, used mainly for caches below L1, that divides a cache's misses by the number of instructions executed, in thousands. It resembles the global miss rate but counts instructions, including non-memory instructions, rather than memory references.

### Non-blocking cache
A cache that keeps serving accesses while a miss is outstanding, supporting hit under miss and miss under miss. With two misses overlapped, stall time is roughly halved compared with a blocking cache.
- Contrast: blocking cache, which serializes misses.

### Not most recently used (NMRU) (L14)
See Not most recently used (NMRU) (L12).

### Physically indexed, physically tagged (PIPT)
A cache that takes both its index and its tag from the physical address, so the TLB translation must finish before the cache lookup starts. Also called a physically accessed or physical cache. No flush is needed on a context switch.
- Formula: `PIPT hit time = TLB hit time + cache hit time`, for example 1 + 1 = 2 cycles.
- (L18) A cache that translates the address first and uses the physical address for both index and tag, so aliasing does not arise.
  - Correct under SMT as long as the TLB feeding it is thread-aware.
- Also in: L18.

### Pipelined cache
A cache whose access is split into stages so that back-to-back hits overlap, driving the wait time behind a previous access toward zero. The actual hit time is unchanged. The split works because the tag check is separated from the data read.
- Stages (3-stage example): index the set and read tags and valid bits; compare tags, decide hit and way, and begin the data read; finish the data read, apply the block offset and return it.
- L1 caches have 1 to 3 cycle hit times; 2-cycle and 3-cycle L1 caches are typically pipelined.

### Prefetch distance
In software prefetching, how many iterations ahead the prefetch targets, as in `prefetch a[i + pdist]`. Too small and part of the memory latency still spills into the access; too large and the data may be evicted before use. The right value depends on the hardware and may not carry over to a faster processor.
- Formula: distance = miss penalty / cycles per iteration, for example 200 / 10 = 20 iterations.
- Check: the data prefetched must survive the bytes streamed in before its use; in the lecture quiz `a[i + 1]` survives 8,000 bytes in a 16 KB cache but `a[i + 20]` would not survive 160,000 bytes.

### Prefetch instruction
An ISA instruction that requests a block into the cache ahead of use, placed by the compiler or programmer. It is the software form of prefetching.
- Example: `prefetch a[i + pdist];` inside a loop that sums `a[i]`.

### Prefetching
Bringing data into the cache before the program asks for it, so the memory latency is paid before the load instead of during it. It reduces the miss rate. A correct guess turns a miss into a hit; a wrong guess leaves the real access a miss and adds cache pollution.
- Forms: software (prefetch instructions) and hardware (stream buffer, stride-based, correlating).

### Pseudo-LRU (PLRU)
A replacement policy that keeps one bit per line, set to 1 on access, and replaces a line whose bit is 0. When setting a bit would leave no 0 bits, all other bits are cleared. A hit only sets one bit, so per-hit work is small.
- Storage: n bits per set, for example 8 bits for 8 ways against 24 for LRU.
- Accuracy: right after a reset it behaves like NMRU; with all but one bit set, the remaining 0 line is exactly the LRU line. In general it tracks recency at least as well as NMRU and less well than LRU.

### Random replacement (L14)
See Random replacement (L12).

### Row-major order
The array layout used by C, in which consecutive elements of a row are neighbours in memory and consecutive elements of a column are a whole row apart. The address of `a[j][i]` is the base plus `(j * N + i)` times the element size.

### Stream buffer
A hardware prefetcher that detects sequential block accesses (block k, then k+1, ...) and fetches the following sequential blocks ahead of use, usually several blocks ahead so the data arrives in time.

### Stride-based prefetcher
A hardware prefetcher that detects accesses a fixed distance apart (A, A+d, A+2d, ...) and fetches an address an integer multiple of the stride ahead.

### Three Cs
A classification of every cache miss by cause: compulsory, capacity and conflict. A miss is classified by checking hypothetical caches in descending order of size and associativity: an infinite cache, then a fully associative cache of the real size.
- Fixes: a larger cache cuts capacity misses; higher associativity or a better replacement policy cuts conflict misses. Both raise hit time.

### Translation look-aside buffer (TLB) (L14)
See Translation look-aside buffer (TLB) (L13).

### Virtually indexed, physically tagged (VIPT)
A cache that takes its set index from the virtual address and its tag from the physical address, running the cache set read and the TLB lookup in parallel and comparing the TLB's frame number with the set's physical tags. It keeps the TLB off the critical path and needs no flush on a context switch.
- Formula: hit time = max(cache hit time, TLB hit time), usually the cache hit time since the TLB is faster.
- Alias-free when the index and block offset bits fall within the page offset, so the virtual index equals the physical index: `cache size <= associativity x page size`.
- Example: 4-way, 16-byte blocks, 8 KB pages gives 13 - 4 = 9 index bits, so at most 2^9 x 16 x 4 = 32 KB.
- Real L1 caches sit at the limit, for example 8-way x 4 KB = 32 KB in Core 2 through Haswell.
- (L18) A cache whose set index comes from the virtual address (in practice the page offset) while the stored tag is physical. The TLB translates the virtual page number in parallel, and the access hits only if the stored tag equals the physical frame number.
  - Correct under SMT with a thread-aware TLB, provided there is no aliasing, that is, the index bits lie within the page offset.
- Also in: L18.

### Virtually indexed, virtually tagged (VIVT)
A cache that uses the virtual address for both index and tag, consulting the TLB for the physical address only on a miss. It promises hit time equal to cache hit time and no TLB energy on hits.
- Problems: the TLB must still be read on every access to check permissions; virtual addresses are per process, so the cache must be flushed on each context switch; and aliases can sit in different sets.
- Context switches come about every 1 ms, which is millions of cycles at gigahertz clock rates, but a large cache needs many misses to refill after each flush.
- (L18) A cache that uses the virtual address for both index and tag; the TLB is not on the hit path.
  - Does not work with SMT: two threads can send the same virtual address for different physical data, and the cache cannot tell them apart, so it can return the wrong data.
  - A coarse-grain multi-threaded core can flush it on each thread switch; SMT has no switch point, so flushing is not an option.
- Also in: L18.

### Way prediction
A technique for set-associative caches that guesses which way of the selected set holds the block and checks only that tag first. A correct guess costs about a direct-mapped access; a wrong guess falls back to the full set check. It aims at the miss rate of a set-associative cache with the hit time of a direct-mapped one.
- Example: a 32 KB 8-way cache (2-cycle hit, 90% hit rate, 20-cycle penalty) has AMAT 4; a 4 KB direct-mapped cache (1 cycle, 70%) has 7; the 8-way cache with way prediction correct 70% of the time has 0.70 x 1 + 0.30 x 2 + 0.10 x 20 = 3.3.
- Applies to fully associative and set-associative caches, not to direct-mapped caches, which have nothing to guess.

## L15 Memory

### Access scheduling (DRAM)
Reordering the pending cache misses that reach memory so that accesses to the same row (page) are served together. Each row is then opened once, read or written several times from the row buffer, and closed once, instead of being reopened for every access.
- Example: seven misses with no consecutive same-row pair take 7 x (10 + 2 + 5) = 119 ns; grouped by row they take 74 ns, saving three open/close pairs of 15 ns each.
- Contrast: serving misses in arrival order, which pays a page open and close per access.

### Access transistor
The transistor in a memory cell that acts as a switch between the cell's storage element and its bitline. The wordline drives its gate: with the wordline high the cell is connected to the bitline, with it low the cell is isolated.
- An SRAM cell has two, one per complementary bitline; a DRAM cell has one, which is its only transistor.

### Bitline
A vertical wire in a memory array that runs down many cells, one per row. When a wordline selects a row, each selected cell reads onto or is written from its own bitline.
- Bitlines are long and heavily loaded, so the weak cells change their voltage only slowly or slightly, which is why sense amplifiers are needed.

### Capacitance (C) (L15)
See Capacitance (C) (L01).

### Column decoder
The circuit that takes the column-address bits and selects one bit from the row buffer as the output. On a write it steers the new value into the matching position of the row buffer.
- Contrast: row decoder, which uses the other part of the address to pick a wordline.

### Complementary bitlines
The pair of bitlines per column in an SRAM array, b and its complement b-bar, connected to the two sides of the cell's inverter loop through two access transistors on the same wordline.
- Write: drive b and b-bar to opposite values, pushing both sides of the loop the same way so it flips more easily.
- Read: the cell drives its value on b and the complement on b-bar, and the reader senses the difference.
- Contrast: a DRAM cell uses a single bitline, which saves wiring and area.

### Cross-coupled inverters
The storage element of an SRAM cell: two inverters wired in a loop, each output feeding the other's input. The loop is stable and keeps restoring its own value, so the bit is held for as long as power is supplied, with no refresh.
- Each inverter takes two transistors, so the loop uses four.
- The inverter transistors are small and weak so that a strong bitline driver can overpower the loop during a write.

### Destructive read
A read that destroys the stored value. In DRAM, raising the wordline lets the capacitor's charge flow onto the bitline, leaving the cell drained, so every read must be followed by writing the value back.
- Contrast: an SRAM read leaves the value unchanged.

### Differential sensing
Reading an SRAM cell by watching the voltage difference between b and b-bar rather than the level of one line. Both bitlines are precharged to about the midpoint, the cell pulls one up and the other down, and the direction of the gap is visible early while the swing is still small.
- Faster and more reliable than single-ended sensing, which must wait for one line to cross a logic threshold.

### DRAM cell (1T cell)
A DRAM bit: one access transistor, gated by the wordline, connecting a capacitor to a single bitline. A charged capacitor holds 1 and an empty one holds 0.
- Write: raise the wordline and drive the bitline high to charge the capacitor (1) or hold it low to discharge it (0).
- The cell forgets over time through leakage and forgets when read (destructive read).
- Contrast: SRAM cell (6T cell), which needs six transistors and two bitlines but keeps its value without refresh.

### DRAM write
Writing one bit into DRAM by going through the row buffer, since driving a value toward the array would disturb every cell on the selected row. The steps are row select, read the whole row into the row buffer, change one bit in the buffer via the column decoder, then write the whole buffer back to the row.
- A write is a read-then-write of a full row that differs from a read only in the one changed bit, and it refreshes the row as a side effect.

### Dynamic random access memory (DRAM)
A random access memory that stores each bit as charge on a capacitor behind one transistor. It is cheap and dense per bit but slower than SRAM, and its data fades over time unless refreshed; "dynamic" refers to this need for refresh.
- Used for main memory.
- Slower than SRAM because each read must also restore the row, and the cell drives its bitline more weakly, so sensing takes longer.
- Contrast: static random access memory (SRAM).

### Fast page mode
A DRAM technique that keeps a row open in the row buffer so that later accesses to the same row need only a column decode, skipping the row decode, bitline transfer and sensing. The open and close costs are paid once and spread over all accesses to the open page.
- Sequence: open the page (row address, select row, sense, latch into row buffer); do any number of reads and writes by column address; close the page.
- The write-back is delayed until the close, so while the page is open the row buffer holds the only valid copy of the row.

### Front-side bus (FSB)
The external connection from the processor's pins that carries last-level cache misses and write-backs off chip to a separate memory controller.
- Removed when the memory controller is integrated onto the processor chip.

### Integrated memory controller
A memory controller placed on the processor chip, so requests go directly through on-chip wiring to the memory channels and the front-side bus disappears.
- Cuts memory latency by roughly 10 to 30% in practice.
- On-chip wiring is plentiful, so the link between the cores and the controller is short and has high bandwidth; the controller can also be made smart, for example by reordering requests.
- Ties the processor to the DRAM types its controller supports, which pushed the industry to standardize the DRAM-processor protocols.

### Leakage current (L15)
See Leakage current (L01).

### Memory array
A grid of bit cells with horizontal wordlines and vertical bitlines, one cell at each crossing. Raising a wordline selects every cell on that row, and each selected cell connects to its own bitline.
- A chip returns more than one bit per address by replicating the array: n arrays given the same row and column address return n bits.

### Memory channel
A link from the memory controller to the DRAM modules. Several channels hang off one controller, which routes each request to one of them; they carry the DRAM operations such as open a row, transfer data and close the row.

### Memory controller
The unit that translates generic processor memory requests into DRAM-specific operations, such as sending a row address and a column address. As a separate chip at the far end of the front-side bus, it keeps the processor independent of the memory type.
- Contrast: integrated memory controller, on the processor chip.

### Memory latency (L15)
See Memory latency (L01).

### Page (DRAM)
In DRAM, the set of bits read out by selecting one row, one bit per bitline; a row's worth of bits, typically thousands. Unrelated to virtual-memory pages.

### Page close
The final step of a fast page mode access: the sense amplifiers write the row buffer contents back into the row, freeing the array for an access to a different row.
- Example: 5 ns in the access scheduling quiz.

### Page open
The first step of a fast page mode access: supply the row address, select the row, sense-amplify the bitlines and latch the row into the row buffer.
- Example: 10 ns in the access scheduling quiz, against 2 ns for each read from the row buffer.

### Precharge
Setting both SRAM bitlines to roughly the midpoint between the 0 and 1 voltages before a read, so the cell's pull on b and b-bar shows up as a growing difference that differential sensing can detect early.

### Random access
Access in which any location can be reached directly by its address, in any order, without scanning past the others. Both SRAM and DRAM are random access memories.
- It does not mean every access takes the same time: fast page mode makes some DRAM accesses much faster than others.
- Contrast: sequential access.

### Read-then-write
The DRAM access pattern in which, after the sense amplifiers resolve a row, they reverse direction and drive each bitline to the sensed value, recharging every cell in the row. Every DRAM read and write is a read-then-write of a whole row.
- Required because DRAM reads are destructive.
- Also restores leaked charge, so it refreshes the row.

### Refresh
Periodically reading each DRAM row and writing it back at full voltage before leakage makes its values unrecoverable. A refresh is a read-then-write of one whole row, costs the same time as a read and blocks data reads while it runs.
- Processor accesses cannot be relied on to refresh rows, because frequently used data hits in the cache and never reaches its DRAM row.
- Example: 4096 rows refreshed every 500 us take 8,192,000 x 25 ns = 0.2048 s of each second, leaving 31,808,000 of 40,000,000 possible reads per second.

### Refresh period
The time T a DRAM cell can go without being rewritten before its value can no longer be recovered. Every row must be refreshed within T.
- Formula: with N rows, one row refresh every T/N seconds on average, a rate of N/T row refreshes per second.

### Refresh row counter
A counter inside the DRAM chip that starts at row 0 and steps through the rows in turn, read-then-writing one row at each step, so that the chip refreshes itself.

### Row buffer
The latch that holds the full-level bits of the entire selected row after the sense amplifiers resolve them. The column decoder selects the output bit from it, writes modify it before write-back, and fast page mode serves repeated accesses to the same row from it.

### Row decoder
The circuit that takes the row-address bits and activates exactly one wordline, connecting every cell in that row to its bitline.
- Contrast: column decoder.

### Sense amplifier
Circuitry at the end of each bitline that detects the small voltage change a weak cell produces and amplifies it to a full 0 or 1 level. In DRAM the sense amplifiers also drive the values back onto the bitlines to restore the row.
- The sense amplifier block is larger than a row of cells, but there is one sense amplifier per bitline, shared by every cell on that bitline, so its area is paid once per bitline.

### Sequential access
Access in which reaching an address means scanning past everything stored before it, as on a tape.
- Contrast: random access.
- (L16) Access in which data is reached in order along the medium, with no way to jump directly to an arbitrary position. Magnetic tape works this way, winding the tape until the target passes under the head.
  - Example: reading a whole 1 GB file suits tape and disk; reading only its first and last byte suits disk only, since tape must wind through the whole file.
  - Contrast: a disk has random access, moving its head to any cylinder.
- Also in: L16.

### SRAM cell (6T cell)
An SRAM bit built from six transistors: two cross-coupled inverters (four transistors) that store the value and two access transistors that connect the two sides of the loop to the complementary bitlines b and b-bar.
- Keeps its value without refresh and reads non-destructively.
- Contrast: DRAM cell (1T cell), which is smaller and cheaper but needs refresh.

### Static random access memory (SRAM)
A random access memory that stores each bit in a loop of cross-coupled inverters, keeping it for as long as power is supplied without refresh. It is fast but needs several transistors per bit, so it costs more and is less dense than DRAM.
- Used for caches and other small, fast structures.
- "Static" means no refresh while powered; SRAM is still volatile.
- Contrast: dynamic random access memory (DRAM).

### Trench cell
A DRAM cell in which the capacitor is formed inside a deep trench etched into the silicon substrate, underneath the access transistor. The trench depth gives the capacitor a large plate area while the footprint stays about the size of one transistor.
- Harder to manufacture than a flat transistor and capacitor side by side, but cheaper overall because chip cost grows quickly with die area.

### Volatile memory
Memory that loses its contents when power is removed. Both SRAM and DRAM are volatile.

### Wordline
A horizontal wire in a memory array that runs across many cells, one per column, and drives the gates of their access transistors. Raising a wordline connects every cell on that row to its bitline.

## L16 Storage

### Bus controller
A device that links two levels of the I/O bus hierarchy by translating between them. A SATA controller is itself a PCIe device on the mezzanine bus and drives its own SATA bus where the disks sit.
- Because each controller translates between two buses, a new version of one bus standard does not break devices on the other, so each standard can change at its own pace.

### Controller time
The component of disk access time in which the disk controller checks the sector's checksum and confirms the sector is correct. Its length is set by controller speed.
- Controllers improve at a modest rate and are a small, shrinking share of total access time.

### Cylinder
The set of tracks at the same radial distance from the spindle, one on each surface. Because all heads move together, every track in a cylinder is under its head at the same time and can be accessed without moving the head assembly.
- The number of tracks per surface equals the number of cylinders.

### Data read time
The component of disk access time in which the head reads from the sector's preamble through the end of the sector. It takes the fraction of a rotation that one sector occupies.
- Formula: data read time = (1 / sectors per track) x (time per rotation)
- Example: with 10 sectors per track and 10 ms per rotation, reading one sector takes 1 ms.

### Disk access time
The total time for one access to a spinning disk, the sum of its mechanical and electronic steps in the order they occur. It assumes the platters are already spinning and excludes queuing delay.
- Formula: access time = seek time + rotational latency + data read time + controller time + I/O bus time
- Example: 1000 cylinders, 10 us per cylinder, 100 rotations per second, 10 sectors per track, ideal controller and bus: 5 ms seek + 5 ms rotational latency + 1 ms data read = 11 ms on average.
- Seek time and rotational latency dominate; the data transfer itself is the cheap part.

### Disk capacity
The amount of data a magnetic disk holds, the product of its geometry. It has grown exponentially, roughly doubling every 1 to 2 years, the only disk trend that improves quickly.
- Formula: capacity = platters x 2 surfaces x tracks per surface x sectors per track x bytes per sector
- Typical values: 1 to 4 platters, thousands of tracks per surface, tens to hundreds of sectors per track, 0.5 to 1 KB per sector.

### DRAM-plus-battery SSD
A solid-state disk that holds data in DRAM, with a controller that keeps refreshing the DRAM and a battery so the contents survive while the computer is off. It is very fast, reliable and very expensive.
- It is a poor archive: once the battery runs down, the data is lost.
- Contrast: a flash SSD keeps data with no power at all.

### Flash memory
Non-volatile memory built with transistor technology similar to DRAM and processors, so it improves with Moore's law. Used as storage it is much faster than disk but slower than DRAM, uses little power because nothing moves, and has smaller capacity (GB versus TB for disks).
- Its main advantage over a DRAM-plus-battery SSD is that it keeps data without power.
- Contrast: magnetic disk wins on capacity and cost per GB; flash wins on speed, power and shock resistance.

### Head assembly
The arm structure that carries all the magnetic heads and moves them in unison, so every head is always at the same radial distance from the spindle.
- Because there is one assembly, a disk serves only one access at a time.

### Hybrid magnetic-flash storage
A storage design that uses flash memory as a cache for a magnetic disk. Bulk data lives on the disk; frequently accessed data is kept on the flash.
- If the flash holds the working data, the disk can be spun down and is spun up only on a flash miss, when requested data is not in the flash.
- Both media are non-volatile, so turning the machine off loses nothing; a disk-plus-DRAM hybrid would not have this property.
- Example: in the lesson's quiz, disk only takes 160 s, flash only 12.04 s, and disk with a 4 GB flash cache 52.04 s, at a cost close to the plain disk.

### I/O bus hierarchy
The arrangement of buses in a system, each tuned to the devices attached to it, linked through controllers. Buses near the processor need to keep getting faster; buses for slow devices need stable, widely adopted standards.
- Levels: mezzanine bus (PCIe), storage bus (SATA, SCSI), peripheral bus (USB).
- The top of the hierarchy chases speed; the bottom chases compatibility.

### I/O bus time
The last component of disk access time: the time to send the verified data over the I/O bus to main memory. Its length is set by bus speed.

### Magnetic disk
Storage that holds bits as magnetized regions on spinning platters, read by heads on a moving head assembly; today usually called a hard disk. Floppy disks work the same way.
- Its speed is bound by moving parts and materials, which do not follow Moore's law, so access time improves slowly while capacity grows quickly.
- Only how the enclosure connects to the rest of the computer is standardized, so its internals can change with each new technology.

### Magnetic head
The element that reads one surface of a platter. There is one head per surface, and all heads sit on the common head assembly.
- It flies so close to the surface that dust or smudges can disturb it, which is why a hard drive is a sealed enclosure.

### Magnetic tape
Backup (secondary) storage with large capacity and replaceable media: the cartridge is separate from the tape machine, so a full tape can be swapped for another. Access is sequential.
- Suited to writing and restoring backups; poor for random access such as virtual memory.
- It also holds data that has not been used for a long time and was moved off the disk.
- It is dying out: low production volume keeps its unit cost high, and a complete hard drive, with its motor, head assembly and electronics, now costs less than some tape plus the machine that reads it. A USB drive is a hard disk with a USB interface and is used for backup.

### Mezzanine bus
The fastest bus in the I/O bus hierarchy, connecting the processor to fast devices such as graphics and to the controllers of lower buses. Example: Peripheral Component Interconnect Express (PCIe).
- Its standard changes most often, because the devices on it can use the full bandwidth; short connections help its speed.

### Non-volatile storage
Storage that keeps its data without power. Magnetic disk and flash are non-volatile; DRAM is not, since it needs power to hold its contents.

### Optical disk
A disk with platter and track layout like a magnetic disk, read by a laser whose reflection off the surface a detector turns into 0s and 1s. Examples: CD, DVD.
- With no head near the surface and no mechanical contact, it tolerates dust and smudges, so the disk can be removed and carried.
- The media format must be standardized so any drive can read any disk, so improvements wait for the standards process, where companies agree on a standard, and only then reach products.

### Peripheral bus
The slowest level of the I/O bus hierarchy, for slow, cheap, widespread peripherals. Example: a USB hub.
- Its standards are long-stable and change rarely, which supports mass production, cheap parts and swapping devices between machines.

### Platter
A disk coated with magnetic material on both sides, each surface holding data bits. All platters are fixed to one spindle and rotate together.

### Preamble
A recognizable bit pattern at the start of each sector that marks where the sector begins and tells the head which sector it is. After a seek, the heads watch for a preamble to learn their position along the track and tell whether it is the target sector.

### Queuing delay
The time a disk request waits for earlier accesses to finish before the head can move for it. It is not part of disk access time but adds to the time the operating system sees, and under load it is a large part of the total.
- Formula: request time seen by the OS = queuing delay + access time
- It arises because a disk, unlike a cache or DRAM, cannot have several accesses in flight at once.

### Rotation speed
How fast the platters spin, in rotations per minute (RPM). It has gone from 5,000 to 10,000 to 15,000 RPM, held back by platter materials and by noise, since faster disks are louder and higher pitched.
- Example: 5,000 RPM gives 12 ms per rotation and 6 ms average rotational latency; 15,000 RPM gives 4 ms and 2 ms.

### Rotational latency
The component of disk access time in which, with the heads on the right cylinder, the disk waits for the target sector's preamble to rotate under the head. For a random sector the average is half a rotation.
- Formula: average rotational latency = 0.5 x time per rotation
- Example: at 100 rotations per second, one rotation is 10 ms, so the average rotational latency is 5 ms.

### Sector
The division of a track and the smallest unit a disk can read. It presents, in order, a preamble, the data, and a checksum or error-correction code that detects and corrects read errors.
- Typical size: 0.5 to 1 KB.

### Seek time
The component of disk access time in which the head assembly moves the heads radially to the cylinder holding the target data. Its length depends on the distance in cylinders and the head movement speed.
- Example: 1000 cylinders at 10 us per cylinder, average distance 500 cylinders, gives 5 ms.
- It has stayed near 5 to 10 ms. Faster head movement conflicts with precise stopping, so most gains came from smaller platters (5 to 3.5 to 2.5 inches).

### Sequential access (L16)
See Sequential access (L15).

### Solid-state disk (SSD)
Storage made only of solid-state electronic parts, with nothing that spins. It is not a disk; the name stuck because it is intended as a replacement for a disk.
- Two designs: DRAM plus battery, and flash.

### Spin-up
Bringing a stopped disk up to rotation speed before it can be accessed, which adds several seconds, a few hundred times a typical 10 ms access. A frequently accessed disk stays spinning, so the cost is paid rarely.

### Spindle
The motor-driven shaft to which every platter is fixed, so all platters rotate together at one uniform speed.

### Standardized I/O bus
A bus defined by a standard so that devices from one vendor work in computers built by another. The cost of that interoperability is that the bus improves in steps, only when a new version of the standard is agreed and adopted, lagging the underlying technology.

### Storage bus
The level of the I/O bus hierarchy that connects hard drives and other storage. Examples: Serial Advanced Technology Attachment (SATA), Small Computer System Interface (SCSI).
- Slower than the mezzanine bus and changes less often, since the devices are slow and a faster bus would add little.

### Storage latency
The response time of a storage device: how long it takes to return a requested page of data. It improves very slowly, more slowly than DRAM latency, so it falls further behind DRAM over time.
- Example: a disk access takes about 10 ms and a DRAM access well under 1 us, so DRAM has at least 1,000 times lower latency (at least three orders of magnitude), yet disk stays in use because it is about 100x cheaper per GB.

### Storage reliability
The property that stored data survives. It matters more for storage than for most components: a failed processor is replaced and the machine returns to normal, but a failed disk loses its programs, data and settings.

### Storage roles
The two main uses of storage: holding every file (programs, data, settings, the operating system) and backing virtual memory, holding pages that do not fit in physical memory until a program touches them.

### Storage throughput
The number of bytes a storage device delivers per unit time. It improves, but more slowly than processor speed, so it falls further behind over time.

### Track
The circle a head traces on its surface while the head assembly holds still, at a fixed radial distance from the spindle. Data is laid out track by track, and reaching another track requires moving the assembly.

## L17 Fault Tolerance

### Activated fault
A fault that has been triggered by the input or condition that exposes it, so that it produces a wrong value inside the system. Activation turns a latent error into an effective error.
- Example: an `add()` that returns 7 for `add(5, 3)` is activated when a program actually calls `add(5, 3)`.
- Contrast: latent error, a fault that exists but has not yet been triggered.

### Availability
The fraction of total time a system spends in service accomplishment. It depends on both how often the system fails and how long each repair takes.
- Formula: availability = MTTF / (MTTF + MTTR).
- Example: a disk with MTTF = 10 months and MTTR = 2 months has availability 10 / 12 = 83.33%.
- Contrast: reliability, which measures only how long service runs before an interruption. A system that fails often but recovers almost instantly has poor reliability and good availability.

### Block-interleaved parity
A disk-array layout in which data is striped in blocks across N - 1 disks and each parity block is the XOR of the corresponding blocks on those data disks. Any one lost block is rebuilt by XOR-ing the corresponding blocks on all surviving disks, parity included.
- Example: with four disks, Parity 0,1,2 = S0 XOR S1 XOR S2.
- Contrast: distributed block-interleaved parity (RAID 5), which rotates the parity block across all disks instead of keeping it on one.

### Checkpointing
A recovery technique: the system saves its state at regular intervals while it works correctly and, when an error is detected, restores the last saved state and continues. It suits systems with many transient and intermittent faults.
- Saving and restoring must be fast, or users see the recovery as a service interruption.
- It only recovers. It cannot detect errors and needs a separate detector, such as two-way redundancy.

### Common-mode fault
A fault that affects every redundant copy of a module at the same time, so the copies fail together rather than independently. Voting cannot tolerate it, however many copies there are.
- Example: an earthquake or building collapse hitting three computers on one desk, or a processor design bug present in all three copies.
- Fixes: place copies in different locations for physical events; give the copies different processor designs, so that a single design mistake affects only one of them and the others still agree.

### Delivered service
The behavior a service actually has: its observed behavior.
- Contrast: specified service, the behavior it should have.

### Dependability
The quality of a system's delivered service that justifies relying on the system to provide it. A dependable system delivers its service as expected, meaning the delivered service matches the specified service.
- Dependability is not a number; reliability and availability are the measurable properties built on it.

### Design fault
A fault in which the design itself is wrong, covering software bugs and hardware design mistakes. Design faults are typically permanent, since every unit built to the design carries the flaw.
- Example: the FDIV bug in the original Intel Pentium, whose divider gave wrong quotients for some operands.
- Contrast: hardware fault, where the design is correct but the physical part does not follow it.

### Dual-module redundancy (DMR)
N-module redundancy with N = 2: two modules do the same work and their results are compared. A mismatch detects one faulty module, and any number of faults inside it, but cannot say which module is right, so DMR cannot correct.
- Recovery must come from elsewhere, such as rolling back to a checkpoint.
- If both modules are faulty, the comparison still catches faults that affect different results, and misses them only when both modules give the same wrong answer for the same result.
- Also called two-way redundancy.

### Effective error
A wrong value inside the system produced by an activated fault.
- Example: a program calls `add(5, 3)`, gets 7, and stores it in a variable.
- Contrast: latent error, a fault that has not yet been activated.

### Environmental fault
A fault caused by something outside the system, such as fire, a power failure or sabotage.
- Example: a phone getting wet (transient, environmental).
- A backup battery or generator can keep a power failure from ever reaching system behavior.

### Error
A deviation inside the system: the actual behavior somewhere within the system differs from the specified behavior. Every error starts from an activated fault, but not every error becomes a failure.
- Example: `if (add(5, 3) > 0)` computes the wrong 7, which is an error, but takes the same branch as 8 would, so there is no failure.
- Contrast: fault (deviation of one module) and failure (deviation of the whole system).

### Error detection and correction code
Extra information computed from data bits and stored with them, so that bit flips, up to the number the code is designed for, make the stored check information disagree with the data. Weak codes only detect errors; stronger ones also locate and fix the flipped bits.
- Examples, roughly in order of strength: parity, SECDED, Reed-Solomon.
- Cheaper than replicating stored data for memory and storage.

### Error-correcting code (ECC)
An error detection and correction code with enough check bits to locate a flipped bit and fix it, not just notice it. Memory sold as ECC DRAM applies such a code to every stored word, so single-bit flips are corrected silently on reads.
- Example: SECDED.
- In RAID 1 and RAID 4, each disk's per-sector ECC identifies which disk holds bad data.

### Failure
A deviation of the whole system from its specified behavior, visible from outside the system. Every failure starts from an error, but not every error becomes a failure.
- Example: a wrong value from `add(5, 3)` used to schedule a meeting at 7 AM instead of 8 AM.
- Contrast: fault (module level) and error (internal state).

### Failure rate
The number of failures per disk (or module) per unit time, written f and assumed constant over time. Failure rates of components that must all work add up.
- Formula: MTTF_1 = 1 / f.
- Formula: for N disks where any failure counts, f_N = N x f_1, so MTTF_N = MTTF_1 / N.
- A constant rate means a surviving disk's expected remaining life does not depend on how long it has already run.

### Faster repair
A way to improve availability by lowering MTTR. It does not change MTTF, so it improves availability only, not reliability.
- Example: keeping a spare hard disk in a drawer, ready to swap in.
- Contrast: fault avoidance and fault tolerance, which improve both reliability and availability.

### Fault
A deviation of one module from its specified behavior. A fault does nothing until it is activated; every error starts from a fault, but not every fault becomes an error.
- Classified by cause (hardware, design, operation, environmental) and by duration (permanent, intermittent, transient).
- Contrast: error (deviation inside the system) and failure (deviation of the whole system).

### Fault avoidance
A way to improve reliability and availability by stopping faults from happening at all.
- Example: a "no coffee in the server room" rule.
- Contrast: fault tolerance, which lets faults happen but stops them becoming failures.

### Fault tolerance
A way to improve reliability and availability by letting faults happen but stopping them from turning into failures, usually through redundancy. Techniques detect errors, recover from them, or both.
- Examples: checkpointing, two-way and three-way redundancy, error-correcting codes, RAID.
- Contrast: fault avoidance, which prevents faults; faster repair, which shortens downtime after a failure.

### Hardware fault
A fault in which the physical hardware does not do what it was designed to do, while the design itself is correct.
- Contrast: design fault, where the design is wrong.

### Intermittent fault
A fault that lasts for a while, goes away, and comes back.
- Example: an overclocked system that crashes, works after a reboot, and later crashes again.
- Contrast: transient fault (does not come back) and permanent fault (never goes away).

### Latent error
A fault that exists but has not yet been activated, so it produces no wrong value. It is a matter of time until the right input or condition activates it.
- Example: an `add()` that is wrong only for `add(5, 3)`, while nobody calls `add(5, 3)`.
- Example: a phone's failure to block operation when wet, harmless until the phone gets wet.
- Contrast: effective error, the wrong value produced once the fault is activated.

### Mean time to data loss (MTTDL)
For disks and disk arrays, the expected time until some data is lost. For a single disk it equals MTTF. For a redundant array it is the right name for the array-level figure, since the array only fails when data is lost.
- Formula: RAID 0 with N disks: MTTDL_N = MTTF_1 / N.
- Formula: two-disk RAID 1, no replacement: 1.5 x MTTF_1.
- Formula: two-disk RAID 1, with replacement: (MTTF_1 / 2) x (MTTF_1 / MTTR_1).
- Formula: RAID 4 or RAID 5 with repair: MTTF_1^2 / (N x (N - 1) x MTTR_1).

### Mean time to failure (MTTF)
The average length of a service accomplishment period, the usual metric of reliability.
- Formula: MTTF = total working time / number of failures; for a constant failure rate, MTTF_1 = 1 / f.
- Example: system A runs for one year, is down for one year and repeats; system B runs for one month, is down for one month and repeats. Both have 50% availability, but A has MTTF = 1 year and B has MTTF = 1 month, so A is far more reliable.
- Example: a disk up 12, 4 and 14 months between 3 failures has MTTF = 30 / 3 = 10 months.

### Mean time to repair (MTTR)
The average time to get from service interruption back to service accomplishment. It is needed, together with MTTF, to compute availability.
- Formula: MTTR = total repair time / number of repairs.
- In RAID analysis, MTTR_1 is the time to replace and rebuild one failed disk; data is lost only if another disk fails inside that window.

### N-module redundancy
A fault tolerance scheme in which N identical modules do the same work and a comparator or voter decides the system output. Its guarantees count faulty modules, not faults.
- N = 2 (DMR): detects one faulty module.
- N = 3 (TMR): corrects one faulty module.
- N = 5 (space shuttle): corrects up to two faulty modules; the shuttle aborted the mission at two wrong results, while the vote was still correct.
- Assumes copies fail independently; common-mode faults defeat it.
- Overkill for memory and storage, where error codes are cheaper; better spent on computation hardware.

### Operation fault
A fault caused by a mistake of an operator or a user.
- Example: an operator told to "replace disk 2" counts from 1 and pulls disk 1, removing a healthy disk from a RAID 5 array that already lost disk 2.
- Shutting down a system nobody is using is an operation fault that interrupts no service.

### Parity bit
One extra bit equal to the XOR of all the data bits it protects. It detects any odd number of bit flips, including a flip of the parity bit itself, but cannot say which bit flipped, so it corrects nothing. An even number of flips goes undetected.
- Example: data 1011 has parity 1; if it reads 1111, the XOR is 0 and the mismatch is detected; if it reads 0111, the XOR is 1 again and the error is missed.
- Example: for DRAM, separate parity arrays computed across the data arrays are better than parity bits inside each array: the data array design is the same for protected and unprotected memory, and a whole data array that fails, for example by selecting the wrong row, is still detected, because the parity bits sit in other arrays that read the correct row. With parity inside each array, the wrong row carries parity bits that match its own data, so nothing is reported.

### Parity disk
In RAID 4, the one disk that holds all the parity blocks and no data. Every write in the array needs a read and a write on it, so it is the write bottleneck and caps write throughput at 1/2 that of one disk.
- Contrast: RAID 5, which spreads parity blocks over all disks and removes the bottleneck.

### Permanent fault
A fault that, once it appears, is never corrected.
- Example: opening a processor to look inside in a way that cannot be undone.
- Design faults are typically permanent.
- Contrast: intermittent and transient faults.

### RAID 0
A RAID level that stripes data across N disks with no redundancy. It improves performance and gives up reliability: losing any one disk loses data.
- Capacity: N disks' worth. Throughput: about N times one disk on average, with lower latency from less queueing; the gain needs the requested stripes spread over the disks, and if every requested stripe sits on one disk the array delivers only that disk's throughput.
- Formula: MTTF_N = MTTDL_N = MTTF_1 / N.
- Example: four 200 GB, 10 MB/s disks with MTTF_1 = 100,000 h give 800 GB, 40 MB/s and MTTF_4 = 25,000 h.

### RAID 1
A RAID level that mirrors data: both disks hold the same data. It tolerates any fault confined to one disk; each sector's ECC says which copy is bad, so two copies are enough to correct.
- Capacity: one disk's worth. Writes: 1x one disk (both copies written at once). Reads: 2x, split between the disks.
- Formula: MTTDL without replacement = MTTF_1 / 2 + MTTF_1 = 1.5 x MTTF_1.
- Formula: MTTDL with replacement = (MTTF_1 / 2) x (MTTF_1 / MTTR_1), assuming MTTR_1 is much smaller than MTTF_1.
- Example: two 200 GB, 10 MB/s disks, MTTF_1 = 100,000 h, MTTR_1 = 24 h give 200 GB, 13.33 MB/s at 50% reads, and about 208,333,333 h MTTDL.

### RAID 4
A RAID level using block-interleaved parity: N - 1 data disks striped as in RAID 0 plus one dedicated parity disk. It tolerates one disk failure at a capacity cost of one disk, and generalizes mirroring (with two disks it is RAID 1).
- Reads: N - 1 times one disk. Writes: 1/2 of one disk, limited by the parity disk.
- Formula: MTTF without repair = MTTF_1 / N + MTTF_1 / (N - 1), worse than one disk for N of 3 or more.
- Formula: MTTF with repair = MTTF_1^2 / (N x (N - 1) x MTTR_1).
- Example: five 200 GB, 10 MB/s disks, MTTF_1 = 100,000 h, MTTR_1 = 24 h give 800 GB, 8.89 MB/s at 50% reads, and about 20,833,333 h.
- Rarely used today; it is the basis for RAID 5.

### RAID 5
A RAID level using distributed block-interleaved parity: parity is computed as in RAID 4, but the parity block rotates from disk to disk row by row, so every disk holds both data and parity. Capacity and reliability equal RAID 4; throughput is higher, so RAID 5 is always preferred over RAID 4.
- Reads: N times one disk. Writes: N/4 times one disk, since each small write's 4 accesses spread across different parity disks.
- Formula: MTTF = MTTF_1^2 / (N x (N - 1) x MTTR_1), the same as RAID 4.
- Example: five 200 GB, 10 MB/s disks give 800 GB, 20 MB/s at 50% reads, and about 20,833,333 h.

### RAID 6
A RAID level that extends RAID 5 with two redundant blocks per group: an ordinary XOR parity block and a check block of a different kind. With two disks lost, the surviving data plus both redundant blocks give equations that recover both missing blocks, so the array survives two disk failures.
- Cost: 2x the redundancy overhead of RAID 5 and 6 accesses per small write instead of 4.
- Pays off only when a second disk fails before the first is replaced; with independent failures this is unlikely, so it is often called overkill.
- Correlated failures, such as an operator pulling the wrong disk during a replacement, make that case less unlikely.

### Redundant array of independent disks (RAID)
A set of physical disks that the rest of the system sees as one disk, which can be larger, more reliable, or both. Its goals are better performance and normal service despite a bad sector or a whole failed disk, cases that per-disk error codes cannot handle.
- Per-disk error codes still run and identify which disk holds bad data, so RAID only has to repair, not locate.
- Levels (RAID 0, 1, 4, 5, 6) are names, not a ranking; some improve only performance, some only reliability, some both.

### Reed-Solomon code
An error detection and correction code that detects and corrects multiple bit errors, including bursts of adjacent bits. Hard disks use it because their errors come in streaks, for example from an oscillating head.
- Contrast: SECDED, which corrects only a single bit.

### Reliability
A measure of continuous service accomplishment: how long a system stays in service accomplishment before an interruption. Its usual metric is MTTF.
- Improved by fault avoidance and fault tolerance, not by faster repair.
- Contrast: availability, the fraction of total time in service accomplishment.

### Service accomplishment
The normal state of a system, in which it delivers the specified service. A failure moves the system from this state to service interruption.
- Contrast: service interruption.

### Service interruption
The state in which a system is not delivering its service. A repair (restoration) moves the system back to service accomplishment.
- Contrast: service accomplishment.

### Single error correction, double error detection (SECDED)
The common ECC: if one bit flips, it detects the flip, identifies the bit and fixes it; if two bits flip, it detects that something is wrong but cannot fix either bit.
- Contrast: parity (detects one flip, corrects nothing) and Reed-Solomon (corrects multiple bit errors).

### Small-write parity update
The way RAID 4 and RAID 5 compute new parity when one data block is written: read the old data and old parity, then write new parity = old parity XOR old data XOR new data, plus the new data. It costs 2 reads and 2 writes regardless of disk count.
- Works because old data XOR new data marks exactly the bits the write flips, and XOR-ing that mask into the old parity flips the same bits.
- Example: old D0 = 1010, new D0 = 1100, old P = 0110: mask 0110, new P = 0000.
- Contrast: reading all other data disks and XOR-ing them with the new data, which costs reads that grow with the number of data disks.

### Specified service
The behavior a service should have: its expected behavior.
- Contrast: delivered service, the behavior it actually has.

### Striping
Splitting consecutive data units across several disks, so consecutive units, called stripes, sit on different disks and can be read in parallel. It is the layout behind RAID 0 and the data layout of RAID 4 and RAID 5.
- Example: with two disks, track 0 goes to disk 0, track 1 to disk 1, track 2 to disk 0, and so on.
- Raises throughput (roughly N times for N disks) and lowers latency, since controllers and buses are faster than disks.

### Transient fault
A fault that happens, then goes away and does not come back.
- Example: an alpha particle strike that flips some chip state, after which the system recovers, for example by a reboot.
- Example: a phone getting wet, since it eventually dries.
- Contrast: intermittent fault (comes back) and permanent fault (never goes away).

### Triple-module redundancy (TMR)
N-module redundancy with N = 3: three modules do the same work and vote, and the majority result is used. It detects and corrects one faulty module, and every fault inside it, on its own. Two faulty modules are survived only if their faults do not corrupt the same result.
- Cost: at least 3x the hardware of an unprotected system, plus the voter.
- Example: three computers on one desk tolerate an alpha particle strike, but not an earthquake or a shared design bug.
- Also called three-way redundancy.

### Voter
The comparator in N-module redundancy that takes the results of the N modules and outputs the majority result. A fault in a minority of modules is outvoted and never becomes a system-level error.

## L18 Multi-Processing

### Amdahl's Law (L18)
See Amdahl's Law (L02).

### Barrier
A synchronization point that blocks each thread until all `NUMPROC` threads have arrived.
- In the shared-memory array sum it is needed between the critical section and the print, so core 0 does not print a partial total.
- Contrast: a mutex gives mutual exclusion; a barrier gives ordering. Unlocking a mutex does not wait for other threads.
- (L20) A global wait: every thread must arrive at the barrier before any thread may leave it. Early arrivals wait; when the last thread arrives, all proceed.
  - Example: threads each add up their own sub-array; a barrier guarantees every thread has finished its part before one thread forms and prints the total, or before all threads use it.
  - Implementation: a shared counter of arrivals, protected by a lock, plus a shared flag that the last arriver sets and the others spin on.
  - Contrast: a lock admits one thread at a time to a critical section; a barrier holds all threads until all have arrived.
- (L21) A synchronization point that every participating core must reach before any core continues. For consistency it acts as acquire and release at once, so ordering is needed on both sides of it.
  - Example: a `LW A` on core 0 and a `SW A` on core 1, placed on opposite sides of a barrier, happen in one fixed order in every run, which removes the data race on A.
- Also in: L20, L21.

### Cache thrashing
Sustained misses that occur when threads sharing a cache keep evicting each other's data.
- Formula: under SMT, thrashing occurs when `WS(T0) + WS(T1) - WS(T0, T1) > size(cache)`; shared data is counted once.
- When each thread fits alone but the pair does not, SMT is usually significantly worse than running the threads one after the other.
- Example: with an 8 KB L1 and working sets A = 10 KB, B = 4 KB, C = 1 KB, run A alone, then B and C together (5 KB fits).

### Centralized shared memory
A multi-processor organization in which each core has a private cache and all caches, main memory and I/O sit on one shared bus. Cores communicate by writing and reading memory locations.
- Limits: the single memory must be large, hence slow, and all cores' misses contend for its bandwidth, so accesses serialize.
- Works well only for small machines: 2, 4, 8, or at most about 16 cores.
- Also called UMA or SMP.

### Chip multi-processor (CMP)
Several separate cores on one chip, each running its own thread at the same time.
- Threads overlap in time, but each core keeps the same sparse slot usage a single thread gives.
- Cost: about 2x a single core for two cores.

### Cluster computer
A distributed-memory system built as a set of complete computers, each with its own processor, memory and I/O, clustered on one network. Also called a multi-computer.

### Coarse-grain multi-threading
Hardware multi-threading in which the core switches to another thread every few cycles. Each thread has its own copy of state such as the registers, so a switch need not save and restore that state to memory.
- Only one thread issues per cycle.
- Needs the least hardware of the three hardware multi-threading variants.

### Critical section
A region of code that only one thread at a time may execute, enforced with a lock such as a mutex.
- Example: `lock(sumLock); allSum += mySum; unlock(sumLock);` keeps two cores from interleaving the read, add and write of `allSum` and losing an update.
- The order in which threads enter is nondeterministic.
- (L20) Also called an atomic section: a stretch of code that threads must execute one at a time. Synchronization is the code that enforces this.
  - Example: the load, increment and store of `Count[L]` in the letter-counting program.
  - Contrast: cache coherence only guarantees a thread sees the latest stored value; it cannot prevent two threads from both loading before either stores.
- Also in: L20.

### Distributed memory
A multi-processor organization in which each core has its own cache and its own slice of main memory that only it can access, plus a NIC linking it to an interconnection network. Data in another core's slice is reached only by explicit messages.
- Scales to far more processors than centralized shared memory, because every remote access is visible in the code and programmers keep communication small.
- Also called a multi-computer or cluster computer.

### Distributed shared memory
Memory split into per-core slices as in distributed memory, but with one physical address space shared by all cores. A load or store to a remote slice is turned by the hardware into a network request.
- This is what NUMA usually names; the shared address space lets the OS choose which slice holds each page.

### Dynamic power (L18)
See Dynamic power (L01).

### Fine-grain multi-threading
Hardware multi-threading in which the core can switch thread every cycle. Each thread has its own registers, and scheduling logic picks a thread each cycle, so one thread's idle cycles are filled by another.
- Each cycle still holds instructions from only one thread.
- Cost: about 1.05x a single core, for a fetch stage that selects among per-thread PCs and a register file with one architectural set per thread.

### Flynn's taxonomy
A classification of parallel machines by the number of instruction streams and the number of data streams, each one or more than one.
- Four classes: SISD, SIMD, MISD, MIMD.

### Hardware multi-threading
A core that holds state for several threads in hardware, between the extremes of separate cores and software time-sharing.
- Variants, in order of increasing hardware: coarse-grain, fine-grain, simultaneous multi-threading (SMT).

### Issue-slot utilization
The fraction of a core's issue slots (width x cycles) that actually issue an instruction.
- Example: one thread on a 4-wide core issuing 2, 1, 3, 0, 0, 4 instructions over 6 cycles uses 10 of 24 slots, about 42%.
- A single thread almost never fills the pipeline; multi-threading aims to fill the idle slots.

### Memory bandwidth contention
Competition among all cores' cache misses for a single shared memory. It serializes memory access, so each added core contributes little or nothing.
- The main limit of centralized shared memory, made worse by the slowness of a large memory.

### Message passing
A parallel programming model in which each core owns private memory and data moves only through explicit `send()` and `recv()` calls.
- Communication and data distribution are done by the programmer; hardware support is simple (a NIC per node and a network).
- Correctness is difficult (deadlock, wrong data distribution), but a correct program has already made communication visible and usually minimized.
- Synchronization comes for free: a core cannot receive data before it has been sent.
- Contrast: shared memory gets distribution for free and spends code on synchronization.

### Moore's Law (L18)
See Moore's Law (L01).

### Multi-processing
Executing more than one thread or process at the same time. Nearly every current computer has several cores, so practically all processing today is multi-processing.
- Multi-processors won on feasibility, not superiority: a single core twice as fast is always preferable to two cores of the old speed, but physics no longer allows it at tolerable power.
- Example: in the same 2 cm^2 and 100 W, two shrunk cores give a speedup of 2.0 against 1.54 for one better core, if the program parallelizes.

### Multimedia extensions (MMX, SSE)
SIMD instruction sets in ordinary processors, in which one instruction operates on several data values. MMX was Intel's first such set; SSE stands for Streaming SIMD Extensions.

### Multiple instruction, multiple data (MIMD)
The Flynn class with more than one instruction stream and more than one data stream: a true multi-processor in which each processor has its own program counter and data stream.
- Most processors today are MIMD, in the form of multi-core processors.

### Multiple instruction, single data (MISD)
The Flynn class in which several programs run at once on the same data stream. Rare in practice.
- Example: the lecture's stream processor, which it calls only the closest case because each stage's output is not the original data; other texts give systolic arrays or redundant flight computers. The lecture says MISD is not used much.

### Mutex
A mutual-exclusion lock: only one thread can hold it at a time, so code between `lock` and `unlock` forms a critical section.
- Contrast: a barrier orders threads; a mutex only excludes them.
- (L20) As mutual exclusion (lock): the synchronization type that lets only one thread at a time into a critical section. A thread calls `lock` before the section and `unlock` after it; an arriving thread acquires an open lock and closes it, or spins while the lock is closed.
  - A lock guarantees no two threads run the protected code at once; it imposes no order among them.
  - Example: `CountLock[L]` gives each letter its own lock, so threads counting different letters do not block each other.
- Also in: L20.

### Network interface card (NIC)
The per-node hardware that links a core in a distributed-memory machine to the interconnection network, carrying its messages.

### Non-uniform memory access (NUMA)
A memory organization in which access time depends on where the data sits: the local slice is fast, a remote slice is slow because the request crosses the network.
- Usually names distributed shared memory, where all cores share one address space.
- Contrast: in UMA every core sees the same access time.

### NUMA page placement
The OS policy of putting each page in the memory slice of the core that uses it, so most accesses stay local and network traffic stays low.
- Place core N's stack pages and the pages mostly accessed by core N in slice N.
- Placing all pages ever touched by core N in slice N fails: a page shared by several cores cannot sit in several slices, and a slice could overflow.

### Performance scaling
The property that a program's performance rises as the number of cores rises. Ideal scaling is linear: double the cores, double the performance.
- Real programs rise, then flatten to a ceiling; each round of work on the program extends scaling to somewhat more cores, at a high cost in effort, and very few programs keep high performance on a huge number of cores.

### Physically indexed, physically tagged (PIPT) (L18)
See Physically indexed, physically tagged (PIPT) (L14).

### Shared ROB (SMT)
A single reorder buffer holding instructions from all SMT threads, interleaved in the order they entered, and committing in that combined order.
- A finished instruction of one thread can wait behind an older unfinished one of another thread, which costs a little performance.
- Much simpler than one ROB per thread, and the common choice in practice.

### Shared-memory programming
A parallel programming model in which all cores load and store to one address space, so communication and data distribution are automatic.
- Hardware support is extensive: shared or distributed memory, caching, and keeping caches consistent.
- Correctness is less difficult than message passing, but performance is very difficult because communication happens implicitly through loads, stores and cache misses.
- Synchronization must be written explicitly, for example a lock and a barrier.
- Contrast: message passing spends code on distribution and gets synchronization for free.

### Simultaneous multi-threading (SMT)
Hardware multi-threading in which the core issues instructions from several threads in the same cycle, sharing its issue slots. Some vendors sell it as hyper-threading.
- Fills issue slots an out-of-order superscalar core would leave idle; two SMT threads on one core can make almost as much progress as two threads on two cores.
- Cost: about 1.1x a single core, against 2x for a second core. The lecture says only that SMT costs slightly more than fine-grain multi-threading and performs very close to a CMP at a small fraction of its cost; the 1.1x figure comes from the course materials.
- Example: one FP-heavy and one integer-only thread on a 2 FP + 2 integer core give about 4 / 1.1 = 3.6 issue per unit cost, against 4 / 2 = 2.0 for dual-core. Two integer-only threads share the same 2 integer slots and give about 1.8, so dual-core wins slightly.
- Shared cache: threads get fast data sharing (one stores, another hits), but share capacity and associativity and can thrash.

### Single instruction, multiple data (SIMD)
The Flynn class in which one program counter drives one instruction stream, but each instruction operates on many data values.
- Examples: vector processors and multimedia extensions such as MMX and SSE.

### Single instruction, single data (SISD)
The Flynn class with one instruction stream and one data stream: the conventional uni-processor.

### SMT per-thread state
The few structures an SMT core duplicates for each thread: the program counter (with logic to choose which PC to fetch from), the register alias table (RAT), and the architectural register file (ARF).
- Decode, reservation stations, execution units and usually the ROB are shared; after renaming, instructions from different threads name distinct physical registers.
- Fetch typically takes the full width from one PC per cycle, choosing the PC each cycle; threads mix later, in the reservation stations.
- This is why SMT adds an increment of cost per thread rather than a whole core.

### Stream processor
A processor through which data passes a sequence of processing stages, each running its own program. The lecture's closest example of MISD, though each stage's output is not the original data; other texts often class stream processors as SIMD.

### Symmetric multi-processor (SMP)
A multi-processor in which every core-cache pair is built and connected identically, so any one is interchangeable with any other. Describes centralized shared memory.

### Thread-aware TLB
A TLB whose entries carry a thread ID (TID) field, one bit for two threads, and whose lookups include the requesting thread's TID. An entry matches only if both the virtual page number and the TID match.
- Needed under SMT because two threads in different processes can use the same virtual address for different physical data.
- Makes VIPT (without aliasing) and PIPT caches correct under SMT.

### Time-sharing
Running several threads on one core by switching between them in software. Shared memory comes for free, but only one thread runs at a time, so there is no real parallel execution.
- Context-switch overhead (OS code and saving and restoring thread state) makes it slower than running the work back to back, but it lets several applications run at once without visible stalls.

### Uniform memory access (UMA)
A memory organization in which main memory is the same distance from every core, so every core sees the same, uniform but long, access time. Modern multi-core chips look like this.
- Contrast: in NUMA access time depends on which slice holds the data.

### Vector processor
A SIMD machine in which one vector instruction operates on whole vectors, for example one vector add sums two vectors.

### Virtually indexed, physically tagged (VIPT) (L18)
See Virtually indexed, physically tagged (VIPT) (L14).

### Virtually indexed, virtually tagged (VIVT) (L18)
See Virtually indexed, virtually tagged (VIVT) (L14).

### Working set
The data a thread touches repeatedly, written WS(T). WS(T0, T1) is the part two threads share.
- The combined footprint `WS(T0) + WS(T1) - WS(T0, T1)` decides whether SMT threads thrash a shared cache.

## L19 Cache Coherence

### Abort and retry
A way to handle a request for a block that another cache holds in M. The holding cache cancels the request with an abort signal on the bus, writes the block back to memory, and the requester retries and reads the now-current data from memory.
- Cost: the read miss waits for two memory accesses, the write-back and the retried read, so it pays roughly double the memory latency.
- Contrast: intervention, where the holding cache sends the data directly to the requester at cache speed.

### Cache coherence
The guarantee that when one core writes a value into its own private cache, other cores reading the same address from their own caches eventually see that write. A coherent system is one in which the private caches together behave as if there were a single memory.
- Private L1 caches are needed because one shared L1 would be too slow and lack the throughput for several cores; they are also what creates the problem.
- Example: core A writes x = 15 into its write-back cache; core B then misses and reads the stale x = 0 from memory.
- Contrast: incoherence, where one location seen from different cores holds different values.
- (L21) The rules for the order in which accesses to a single address are observed by different threads: every thread sees the writes to address X in the same order. It makes no promise about how accesses to two different addresses relate.
  - Contrast: Memory consistency, which orders accesses to different addresses.
- Also in: L21.

### Cache-to-cache transfer
What happens when a cache requests a block that another cache holds as the only up-to-date copy, for example in M, while memory holds a stale value. The holding cache must make sure the requester gets the new data rather than memory's copy.
- Two solutions: abort and retry, or intervention.
- In MSI both caches end in S after the transfer.

### Coherence miss
A miss on a block that was in the cache but was removed by a coherence action, typically an invalidation caused by another core's write. It is the fourth C that a coherent multi-core system adds to compulsory, capacity and conflict misses.
- Example: this core reads a block, another core writes it (invalidating this copy), and this core's next read misses.
- Sub-types: true sharing and false sharing.
- Contrast: compulsory miss, the first-ever access to a block; a miss counts as a coherence miss only if the cache held the block before and lost it to another core's write.

### Coherence requirements
The three conditions on a single memory location X that define coherence precisely.
- 1, uniprocessor behavior: a read of X on core C1 returns C1's most recent write to X if no other core wrote X in between. Any working uniprocessor cache already does this.
- 2, writes eventually become visible: if C1 writes X and C2 reads X a sufficient time later with no other writes in between, C2 gets C1's value. A core may not keep hitting a stale copy forever; this needs deliberate design.
- 3, write serialization: all cores observe any two writes to the same X in the same order.
- Write-update and write-invalidate satisfy requirement 2; snooping and directories satisfy requirement 3.

### Directory
A structure that orders all accesses to each block and records which caches hold it, replacing the broadcast bus for coherence. It is distributed in slices across the cores, so requests for different blocks go to different parts of it.
- It solves the two problems a bus solved for free: observation (it knows which caches to tell about a write) and ordering (accesses to a block are serialized at that block's entry).
- Caches keep the same MOESI states as under snooping; only the transport changes, from broadcast to point-to-point messages.

### Directory entry
The per-block record in the block's home slice: one dirty bit (D) plus one presence bit (P) per cache.
- Formula: entry size = 1 + number of caches bits, e.g. 9 bits per block for 8 cores.
- D = 1 means the block is possibly dirty in some cache, so the directory must check with the holder before serving a new request; D = 1 does not by itself cause a write-back.
- The directory sets D = 1 when it grants E, since a cache in E may move to M silently.
- Limitation: a D-plus-P entry cannot record that a holder is in O rather than S, so it cannot route reads to the owner.

### Directory slice
One part of a distributed directory, typically placed next to a core, serving its own non-overlapping set of blocks with one entry per block. Slices work largely independently, which is where the directory's extra bandwidth comes from.

### Directory-based coherence
A coherence approach in which each block has an ordering point, its directory entry, and caches send requests over a non-broadcast network to the block's home slice instead of broadcasting them. The directory forwards requests only to caches whose presence bits show they may hold the block.
- Benefits: requests for different blocks proceed in parallel through different slices, and caches that do not hold a block see no messages about it.
- Message types: requests from caches to the directory, forwards from the directory to holders, replies from holders, and responses from the directory to the requester.
- Contrast: snooping, which broadcasts every request on one bus and saturates past about 8 to 16 cores.
- (L22) As directory coherence: coherence in which a directory orders the accesses to each block, so no single bus has to serialize every write. In a many-core chip it pairs with a scalable network: the network supplies throughput and the directory supplies ordering.
- Also in: L22.

### Dirty bit (L19)
See Dirty bit (L12).

### Exclusive (E) state
A coherence state in which the cache holds the only copy of a block, with exclusive read and write access, and the block is clean, so memory already matches. A read miss enters E instead of S when no other cache holds the block; a later local write is a hit with no bus traffic and moves the block to M.
- It removes the invalidation that MSI and MOSI need for thread-private data read and then written: 1 bus access for the pair instead of 2.
- A snooped read moves E to S.
- Contrast: Modified (M), which is the same but dirty.

### False sharing
Coherence misses caused by different cores accessing different data that happen to sit in the same cache block. Coherence is tracked per block, not per word, so a write to one variable invalidates another core's copy of an unrelated variable in the same block.
- Contrast: true sharing, where the cores access the same data.

### Four Cs
The classification of cache misses in a coherent multi-core system: compulsory, capacity, conflict and coherence.
- Coherence is the fourth C, added to the three Cs of a uniprocessor.

### Home slice
The directory slice that holds a given block's entry. Every access to the block passes through this entry, and the order in which accesses reach it is the order of those accesses, which serializes them without any global serialization.

### Incoherence
The state in which one memory location, seen from different cores, holds different values. With private write-back caches and no coherence, the copies can drift arbitrarily far apart.
- Example: three cores each load, increment and store A in a fixed order; without coherence core 2 can store 1, 2 or 3.
- The outcomes of a coherent system are a subset of the outcomes of an incoherent one.

### Intervention
A way to handle a request for a block that another cache holds as the only current copy. The holding cache asserts an intervention signal on the bus, telling memory not to respond, and sends the data directly to the requester.
- In MSI memory must also capture the data as it crosses the bus, since both caches end in the clean S state and would otherwise lose the new value.
- Cost: an extra bus signal and logic to suppress memory's response. Most real designs use some form of intervention.
- Contrast: abort and retry, which costs two memory accesses.

### Invalid (I) state
A coherence state in which the block is absent from the cache or present without its valid bit; it corresponds to V = 0 in a uniprocessor cache. Snooped reads and writes leave it unchanged.
- A local read moves I to S (or E); a local write sends a write request, which also fetches the data, and moves I to M.

### MESI protocol
The modified-exclusive-shared-invalid protocol: MSI plus the E state. A read miss with no other holder enters E, so a later write is silent.
- Contrast: MOESI, which also adds O.

### Modified (M) state
A coherence state in which the cache may read and write the block locally and no other cache has a copy; it corresponds to V = 1, D = 1. The block is dirty and this cache holds the only current copy.
- A snooped read forces a write-back (or supply) and moves M to S in MSI, or to O in MOSI; a snooped write moves M to I after supplying the data.
- A cache in M never snoops an invalidation, because every other cache is in I and must send a write request.
- Invariant: if one cache has a block in M, all others are in I.

### MOESI protocol
The modified-owned-exclusive-shared-invalid protocol, combining the E state of MESI and the O state of MOSI. E saves bus requests for private data read then written; O saves memory reads and writes when dirty data is shared.
- Example: in the lecture's seven-step sequence, MESI needs 2 memory reads and 5 bus requests, MOSI 1 and 6, MOESI 1 and 5.

### MOSI protocol
The modified-owned-shared-invalid protocol: MSI plus the O state. A cache in M that snoops a read supplies the data and goes to O instead of writing back and going to S, so memory is not accessed.
- Memory sees the block only when the owner finally evicts it.
- For a private read-then-write it behaves exactly like MSI, with 2 bus accesses.

### MSI protocol
The modified-shared-invalid protocol, one of the simplest invalidation-based snooping coherence protocols. Each cache block is in exactly one of three states, I, S or M, which map onto the V and D bits of a uniprocessor cache.
- Invariants: if one cache has a block in M, all others are in I; if one has it in S, others are in S or I; S and M never coexist.
- From I a local write sends a write request that fetches the data; from S it sends only an invalidation.
- Inefficiencies: every cache-to-cache transfer writes memory, and private data read then written needs an extra invalidation. O and E fix these.

### Owned (O) state
A coherence state in which a block is shared for reading but dirty, and this cache is responsible for it: it supplies the data to caches that request it and writes the block back to memory on replacement. Only one cache can hold a block in O at a time.
- The other holders are in S and do not know the block is dirty.
- A write from O needs an invalidation first and moves to M.
- It avoids memory writes on each cache-to-cache transfer and memory reads while some cache holds the latest value.
- Contrast: Shared (S), which is clean and never answers requests.

### Presence bit (P)
One bit per cache in a directory entry. P[i] = 1 means cache i definitely holds the block in a non-I state; P[i] = 0 means it does not.
- The directory forwards requests and invalidations only to caches with P = 1.
- (L22) A per-tile bit in a directory entry saying that tile may hold a copy of the block. An entry with every presence bit 0 carries no information, which is why a partial directory does not store it.
  - Difference: L19 reads P = 1 as "definitely holds the block"; L22 reads it as "may hold a copy".
- Also in: L22.

### Producer-consumer sharing
An access pattern in which one core repeatedly writes a value and another repeatedly reads it, as with a shared buffer. Write-update suits it: the consumer's reads hit locally.
- Example: 1000 write/read pairs cost 1001 bus uses under optimized write-update and 2000 under optimized write-invalidate.
- Contrast: one core using a block for a long run, where write-invalidate is far cheaper (3 bus uses against 502 in the lecture's quiz).

### Shared (S) state
A coherence state in which the block may be read locally, but a write needs bus action first; it corresponds to V = 1, D = 0. The block is clean, so it is never written back.
- A local write broadcasts an invalidation and moves S to M; a snooped write or invalidation moves S to I.
- S means clean and read-only, not necessarily held by several caches.
- Contrast: the shared bit of the snooping designs, which is a different thing.

### Shared bit
A per-block bit in an optimized snooping cache that records whether another cache may hold the block. A write is broadcast only if the shared bit is 1, so writes to private data, such as thread stacks, stay off the bus.
- In write-update it removes the bus as the bottleneck for unshared blocks.
- In write-invalidate the writer clears it after invalidating the other copies, so later writes are local.

### Shared line
An extra bus line used with the shared bit. A cache that snoops a read or write to a block it holds pulls the line to 1 and sets its own shared bit; the requester sees the line and sets its shared bit too.

### Snooping
A way to order writes in which every request is broadcast on a shared bus and all caches watch ("snoop") it. The bus carries one transaction at a time, so the bus order is the order every core sees, which gives write serialization.
- Bus arbitration decides the order of simultaneous writes; snooping makes every cache follow it.
- Limitation: the bus becomes the bottleneck; past about 8 to 16 cores snooping performs poorly.
- Contrast: directory-based coherence.

### Thread migration
The operating system moving a thread from one core to another. It decides the choice between update and invalidate.
- Under write-update the old core's cache keeps receiving updates until its blocks are replaced; under write-invalidate the first write to each block invalidates the old copy and traffic stops. Threads migrate often, so modern processors use write-invalidate.

### Thread-private data
Data that only one thread ever touches, such as all the data of a single-threaded program or the per-thread stacks of a multithreaded program. In MSI and MOSI a read then write of such a block costs a read miss plus an unneeded invalidation; the E state removes the invalidation.

### True sharing
Coherence misses caused by different cores accessing the same data: one core writes a word that another core uses, so the miss reflects real communication.
- Contrast: false sharing, where the cores use different words that share a block.

### Write serialization
Coherence requirement 3: any two writes to the same location are observed in the same order by all cores, including the cores that did the writing. Requirement 2 alone does not give it: with writes by C1 and C3 and a later read by C2, requirement 2 lets C2 return either value, and requirement 3 adds that every core must make the same choice. It does not say which order is correct; two nearly simultaneous writes may be ordered either way, as long as all cores agree.
- Provided by snooping (the bus order) or by the directory (the order at the home slice).

### Write-invalidate
A coherence approach in which a write prevents hits on all other copies of the block: the writer broadcasts only that the block was written, other holders set V = 0, and their next access misses and refetches. The refetch is served by the cache holding the block dirty, or by memory if none does.
- Benefit: after the first invalidation the writer is the only holder and later writes cost no bus traffic.
- Cost: every write makes the other readers miss on their next read.
- Modern processors use it, mainly because of thread migration.
- Contrast: write-update.

### Write-update
A coherence approach in which the writer broadcasts each write with its address and value, and every cache holding the block overwrites its copy, which stays valid. It is the multi-core analogue of a write-through cache.
- Optimizations: the dirty bit stops every write going to memory, and the shared bit stops writes to unshared blocks going on the bus.
- Benefit: readers keep hitting, which suits producer-consumer sharing.
- Cost: bursts of writes, writes to several words of one block, and migrated threads all generate updates for copies that may never be read.
- Contrast: write-invalidate; and private write-through caches, which keep memory current but leave stale copies in other caches, so they are not coherent.

## L20 Synchronization

### Atomic exchange (EXCH)
An atomic instruction that swaps the contents of a register and a memory location in one indivisible step, addressed with a base register plus offset like `LW` or `SW`.
- Example: `EXCH R1, 78(R2)` swaps R1 with `Mem[78 + R2]`.
- Lock: `R1 = 1; while (R1 == 1) EXCH R1, lock_var;` exits when the swap returns 0, which means the lock was free and is now 1.
- Drawback: it writes the lock on every attempt, even when it swaps 1 for 1, so each waiter needs the block in M state and the block bounces between caches.

### Atomic read-write instruction
An instruction that both reads and writes a memory location as one indivisible operation, so no other thread can write the location between the read and the write. Locks need this property, because acquiring a lock requires a test (a read) and a set (a write).
- Types: atomic exchange, test-and-write, and load linked / store conditional (LL/SC).
- Contrast: a plain load cannot claim a lock and a plain store cannot check whether it is free.

### Barrier (L20)
See Barrier (L18).

### Barrier deadlock on reuse
The failure of the simple barrier when the same variables are reused: a fast thread re-enters the next barrier instance and resets `release` to 0 before a delayed thread has seen it become 1. The delayed thread waits at the first instance, the fast thread waits at the second for an arrival that never comes, and both spin forever.
- Cause: the first arrival of each instance re-initializes `release`, destroying the previous instance's signal.
- Fix: the sense-reversing barrier, which never resets `release`.

### Coherence traffic of spin locks
The bus traffic generated because a lock variable is a shared, cached block and every lock operation is a coherence event. With an EXCH spin lock, each waiter's EXCH is a write that pulls the block in M state into its cache and invalidates the others, so the block bounces among caches for the whole time the lock is held.
- Cost: wasted power on bus transactions and invalidations.
- Cost: the lock holder's own misses queue behind the waiters' traffic, so it holds the lock longer and the waiters spin longer.
- Fix: wait by reading (test-and-write, or the test-and-atomic-op lock), so waiters hit in their own cache in S state.

### Critical section (L20)
See Critical section (L18).

### Deadlock
A state in which each thread waits for an event that only another, also waiting, thread could cause, so none ever proceeds.
- Example: two threads stuck at consecutive instances of the simple barrier.

### Lamport's bakery algorithm
An algorithm that builds a correct lock from ordinary loads and stores only. It works but is complicated and costs tens of instructions per acquisition, so the lock is slow.
- Contrast: special atomic instructions provide the needed atomicity in a single instruction.

### Link register
A hidden processor register in which load linked saves the address it loaded from. Snooped writes by other cores to that address clear it to 0; store conditional succeeds only if its address still matches.
- Programs cannot read or branch on it; only LL and SC use it, implicitly.

### LL/SC lock
A lock built from load linked and store conditional: `MOV R1, 1; LL R2, lock_var; SC R1, lock_var; BNEZ R2, try_lock; BEQZ R1, try_lock`. Leaving requires both that LL saw the lock free (R2 is 0) and that SC succeeded (R1 is 1).
- Checking only the SC result is wrong: when the lock is held, SC writes 1 over 1, succeeds, and the thread leaves without owning the lock.
- Test-and-atomic-op form: move `BNEZ R2, try_lock` before the SC so the thread writes only after LL sees the lock free.

### Load linked (LL)
The first half of an LL/SC pair: a normal load that also saves its address in the link register. Each of LL and SC is atomic by itself, which breaks the "locks need locks" circularity.
- Contrast: store conditional (SC), its partner.
- Motivation: exchange and test-and-write read and write in one instruction, which would need extra memory stages in a five-stage pipeline and slow every instruction; LL and SC each look like an ordinary load or store.

### Lock variable
The shared variable that a lock is built on. It is an ordinary location in shared memory with an address, loaded and stored like any other value; there is no special synchronization memory. Here 0 means unlocked and 1 means locked.
- What makes it a lock is how `lock()` and `unlock()` use it.

### Magic lock
A hypothetical pair of primitives `lock_magic()` and `unlock_magic()` that make whatever runs between them atomic. With them, `lock()` is a retry loop that tests `lock_var` and sets it to 1 inside the magic region. The magic must be released on both the success and the failure path.
- Purpose: shows that `lock()` needs its own atomic test-and-set, the "locks need locks" circularity.

### Mutual exclusion (lock) (L20)
See Mutex (L18).

### Naive lock
A lock that tests and sets the lock variable with two separate ordinary operations: `while (lock_var == 1); lock_var = 1;`. Two threads can both read 0 before either writes 1, so both enter the critical section.
- Fix: the test and the set must be one atomic operation.

### Race (lost update)
An error in which two threads interleave the load, modify and store of a shared variable so that one update is lost.
- Example: two threads each load `Count['A'] = 15`, increment to 16 and store 16; the count should be 17.

### Sense-reversing barrier
A reusable barrier that never resets the shared `release` flag. Each thread flips a private `local_sense` on arrival; the last arriver, detected inside the critical section, resets `count` to 0 and sets `release = local_sense`; every thread then spins until `release == local_sense`.
- Consecutive instances alternate between waiting for 1 and waiting for 0, so `release` behaves like a flip-flop.
- A fast thread entering the next instance waits for the opposite value and cannot change `release` unless it is the last arriver, which requires the slow thread to have arrived too.
- Contrast: the simple barrier, which re-arms `release` to 0 and can deadlock on reuse.

### Simple barrier
A barrier built from a shared `count`, a shared `release` flag and a lock: the first arrival sets `release = 0`, every arrival increments `count`, the thread that sees `count == total` resets `count` and sets `release = 1`, and the others spin until `release == 1`.
- Correct for a single use.
- Not reusable: re-arming `release` can wipe out a signal a delayed thread has not yet seen, causing deadlock.

### Spinning
Waiting by repeatedly checking a shared variable until it changes, such as a lock becoming free or a barrier flag being set. Cache coherence delivers the changed value to the spinning thread.
- Spinning on ordinary loads hits in the local cache and causes no bus traffic; spinning on writes such as EXCH causes block bouncing.

### Store conditional (SC)
The second half of an LL/SC pair: it checks whether its address matches the link register. If so, it performs a normal store and puts 1 in its register; if not, it stores nothing and puts 0 in its register.
- Example: `Try: LL R1, var; R1++; SC R1, var; if (R1 == 0) goto Try;` increments `var` atomically with no lock.
- Limit: one LL/SC pair covers a read-modify-write of a single variable; a critical section that updates several variables still needs a lock.

### Synchronization
The extra code that coordinates threads working on the same program, chiefly locks and barriers. Locks give one thread at a time access to a critical section; barriers hold every thread until all have arrived.
- The lesson assumes each processor performs its loads and stores in program order.

### Test-and-atomic-op lock
A spin lock that separates waiting from acquiring: a waiter spins on ordinary loads while the lock reads 1, and only after seeing 0 attempts the atomic operation (EXCH or SC). If the atomic attempt fails, it returns to spinning on loads.
- Example: `while (R1 == 1) { while (lock_var == 1); EXCH R1, lock_var; }`
- Coherence: waiters hold the block in S state and hit locally, so there is no bus traffic while the lock is held.
- Remaining traffic: a burst at each release, when the unlock write invalidates the copies and every waiter re-reads and competes.

### Test-and-set (TSET)
A test-and-write instruction: if `Mem[Addr] == 0`, it writes the constant 1 into `Mem[Addr]` and sets R1 to 1; otherwise it writes nothing and sets R1 to 0.
- Unlike TSTSW, which writes whatever R1 holds, TSET always writes 1, so a lock loop can start with R1 = 0 and needs no R1 = 1 setup before each attempt.

### Test-and-store word (TSTSW)
The representative test-and-write instruction: if the memory word is 0, it stores R1 there and sets R1 to 1; otherwise it leaves memory alone and sets R1 to 0.
- Lock: `do { R1 = 1; TSTSW R1, lock_var; } while (R1 == 0);`
- Drawback: it reads, decides and maybe writes in one instruction, which is awkward to fit into a pipeline.

### Test-and-write
A family of atomic instructions that read a memory location and write it only if the value meets a condition. While a lock is busy the test fails, so waiters only read, keep a shared cached copy and spin locally; coherence traffic occurs only at release and acquisition.
- Members: test-and-store word (TSTSW), test-and-set (TSET).
- Contrast: atomic exchange writes, and so invalidates, on every attempt.

### Unlock
The operation that releases a lock by writing 0 to the lock variable. A plain store (`SW 0, lock_var`) is enough: only the holder calls it and only the holder writes 0, and failed EXCH attempts by waiters write 1 over 1 without changing the value.
- Contrast: `lock()` needs atomicity because many threads compete for the lock.

## L21 Memory Consistency

### Acquire
The synchronization operation that enters a protected region, such as taking a lock or waiting until a flag is set. A fence goes right after it, so that accesses in the critical section cannot float up above it.
- Example: in the LL/SC lock quiz, `MSYNC` belongs between I4 (`BEQZ R2, Wait`) and I5 (`LW var`), after the acquire succeeds.
- Contrast: Release, the operation that leaves the region, with its fence right before it.

### Barrier (L21)
See Barrier (L18).

### Cache coherence (L21)
See Cache coherence (L19).

### Commit point
The point at which an instruction commits at the head of the reorder buffer (ROB), in program order. Before it, an instruction can be squashed and redone; after it, rollback is no longer possible. A reordered load that has not committed can therefore still be replayed.

### Data race
A dependency between two memory accesses to the same variable, made on different cores, that no synchronization orders. The value read or the final value then depends on timing.
- Patterns: RD -> WR, WR -> RD, and WR -> WR. Two reads of the same variable are not a race.
- Example: core 0 runs `LW A` and core 1 runs `SW A` with no synchronization; either may happen first.

### Data-race-free program
A program in which every pair of conflicting data accesses on different cores is ordered by synchronization such as barriers, locks, or flags. On any relaxed consistency model it behaves exactly as under sequential consistency, because a reordering can only be observed through a conflicting pair that synchronization leaves unordered.
- The synchronization operations themselves must use ordering instructions, for example `MSYNC` after an acquire and before a release.
- If the program has a race the programmer missed, the guarantee lapses and results can vary from run to run.

### Data-ready flag
A synchronization pattern in which one thread writes data and then sets a flag, and another spins on the flag and then reads the data. Coherence orders the flag accesses and the data accesses separately but not against each other, so the pattern needs consistency rules.
- Example: `while (!flag); print(data);` can print 0, 10 or 15 when core 2 runs `data = 10; data = data + 5; flag = 1;`, because a predicted loop exit lets the load of `data` run before the load of `flag` returns 1.
- Fix: `while (!flag); MSYNC;` before using `data`.

### Fence
An instruction across which no memory access may be reordered in either direction. Every access before it completes before it does, and no access after it starts until it completes; accesses on each side still reorder among themselves.
- Example: `MSYNC` (lecture's generic name), `MFENCE` on x86.

### Four orderings
The four possible program-order pairs of accesses by one core to two different addresses A and B: `WR A` -> `WR B`, `WR A` -> `RD B`, `RD A` -> `WR B`, and `RD A` -> `RD B`. A consistency model is described by which of these other cores must observe in program order.
- Sequential consistency enforces all four; a relaxed model drops at least one.
- Accesses to the same address stay in order anyway, through coherence and uniprocessor semantics.

### Memory consistency
The rules for the order in which a processor's accesses to different addresses may be observed by other cores. These rules decide whether synchronization that spans several locations, such as a flag guarding data, works as intended.
- Example: core 1 runs `SW 1 -> D; SW 1 -> F` and core 2 runs `LW F -> R1; LW D -> R2`. If core 2 executes its loads swapped, R1 = 1 and R2 = 0 can occur, which program order forbids, with no coherence violation.
- Contrast: Cache coherence, which orders accesses to the same address.

### Memory-level parallelism (MLP) (L21)
See Memory-level parallelism (MLP) (L14).

### MFENCE
The x86 full memory fence. The lecture calls its fence `MSYNC` an x86 instruction, but x86 has no `MSYNC`; it has `MFENCE`, plus `LFENCE` (load fence) and `SFENCE` (store fence) for loads or stores only.

### MSYNC
The lecture's name for a full memory fence: a non-reorderable instruction that no memory access may cross in either direction. The programmer places it where program order matters, typically after an acquire and before a release.
- Example: in the LL/SC lock quiz, `MSYNC` goes between I4 and I5 and between I7 (`SW var`) and I8 (`SW 0, lock`).

### Non-reorderable access
A special memory instruction, separate from normal `LW` and `SW`, that the hardware does not move relative to other accesses. A relaxed model provides it so the programmer can put back ordering where it matters.
- Contrast: Normal loads and stores, which may be reordered freely.

### Program order
The order of instructions as written in the program, which the reorder buffer (ROB) preserves regardless of when instructions execute.
- Contrast: Execution order, the order in which an out-of-order core actually performs the accesses.

### Read-to-read ordering
The ordering `RD A` -> `RD B`, the one relaxed models drop most often. Letting a later load go ahead of a stalled earlier load gives memory-level parallelism, and relaxing this ordering means no detection or replay hardware is needed for it.
- Cost: the data-ready flag pattern relies on it, so on such a machine the read of `data` can return a stale value unless the consumer's reads are ordered.

### Relaxed consistency
A family of consistency models that each allow one or more of the four orderings to be broken. The hardware has fewer orderings to protect, and the programmer must use the model's synchronization operations or fences where ordering matters.
- Examples: weak consistency, processor consistency, release consistency, lazy release consistency, scope consistency.
- Contrast: Sequential consistency, which keeps all four orderings and is easier to reason about but can limit performance.

### Release
The synchronization operation that leaves a protected region, such as freeing a lock or setting a flag. A fence goes right before it, so that accesses in the critical section cannot sink below it.
- Example: if `SW var` and `SW 0, lock` swap, the lock is freed before `var` is updated and the next holder can read the old value.
- Contrast: Acquire, with its fence right after it.

### Release consistency
A relaxed model that separates synchronization into acquires and releases. Nothing after an acquire may run before it, and nothing before a release may run after it; between those boundaries normal accesses may be reordered freely.
- Contrast: Weak consistency, which treats every synchronization access as a full fence; release consistency knows which side of a critical section each one sits on, which gives the hardware a little more room.

### Reorder, detect, replay
The better implementation of sequential consistency. The core executes loads out of order, watches coherence traffic for invalidations or updates to the address of any load that ran ahead of program order until that load becomes in order, that is, until the accesses before it in program order have completed (it has not committed until then, so it can still be replayed), and replays the load if such a store arrives.
- Example: `LW B` runs before `LW A`, then another core's `SW B` arrives; `LW B` returned the old B, so it is replayed.
- Detection is conservative: any such store counts as a possible violation, without proving the outcome is non-SC.
- Shared data is rarely written in that window, so the common case gets the speed of reordering.

### Replay
Canceling a load that executed early, re-executing it to get the current value, and re-executing every instruction that consumed its old value. It is possible only because the load has not yet passed the commit point.

### SC mode
An operating mode, offered by some processors that can also run a relaxed model, in which behavior follows sequential consistency. It supports a workflow: debug in SC mode, add synchronization until the program is data-race-free, then switch to the relaxed mode for speed.

### Sequential consistency (SC)
A consistency model in which the result of an execution equals that of some execution where each processor performs its own accesses in program order and the accesses of different processors are interleaved arbitrarily. The hardware may reorder internally as long as no program can tell.
- Example: with P1 running `a1; a2` and P2 running `b1; b2`, the order a1, b1, a2, b2 is SC; a2, a1, b1, b2 is not.
- In the lock quiz, `SC` also names the store-conditional instruction.

### Simple SC implementation
Providing sequential consistency by issuing each memory access only after all of the core's previous accesses have completed. It is correct and slow: memory-level parallelism drops to 1, so misses pay their full latency in series.
- Contrast: Reorder, detect, replay, which keeps most of the overlap.

### Synchronization access
In weak consistency, an access used for synchronization, kept in order with other synchronization accesses. Normal accesses may be reordered freely among themselves but not across a synchronization access.

### Thread termination pattern
A synchronization pattern in which thread A creates thread B, B updates `data`, and A waits through a system call for the OS to mark B as completed before using `data`. The check inside the wait is a branch that can be predicted, so without ordering rules across addresses A may read `data` before B's update is visible.

### Weak consistency
A relaxed model that separates synchronization accesses from all other accesses. Synchronization accesses stay in order, and normal accesses may be reordered among themselves but not across a synchronization access.
- Contrast: Release consistency, which splits synchronization into acquire and release.

## L22 Many Cores

### Block interleaving
A distributed LLC mapping that deals cache sets out to slices round-robin: set 0 to slice 0, set 1 to slice 1, and so on, wrapping around. The slice number is the low bits of the set index, i.e. the set index modulo the number of slices.
- Example: 8 slices, 1024 sets. The low 3 of the 10 index bits name the slice, so set 13 (binary ...1101) goes to slice 5; each slice holds 128 sets.
- Example: 16 slices, 256 B blocks, address 0x12345678. Drop the 8 offset bits to get 0x123456; the low hex digit, 6, names the slice.
- Spreads sequential accesses across all slices, but a block is as likely to sit in a far tile as in the requester's own, so many LLC hits pay several mesh hops.
- Contrast: page interleaving, which keeps a whole page in one slice and lets the OS choose that slice.

### Bus (shared bus)
A single interconnect shared by all cores that carries one request at a time. Snooping coherence relies on it to put all writes into one order every core observes, and that same serialization caps its throughput.
- Adding tiles makes the bus longer and slower while also adding traffic, so supply falls as demand rises and the bus saturates quickly.
- Example: 4 cores each sending 10M messages/s on a 20M messages/s bus are throttled to 5M each.
- Contrast: mesh, whose total throughput grows with the number of cores.

### Coherence traffic
The invalidation messages and resulting coherence misses caused by writes to shared data, all carried by the interconnect. It grows with core count because more cores issue more writes per second, and on a shared bus it eventually exceeds the bus throughput.
- Fix: a scalable on-chip network combined with directory coherence.

### Cube-root frequency scaling
The rule that a core's clock frequency scales with the cube root of its power share, because dynamic power grows roughly as f^3 when voltage tracks frequency.
- Formula: f proportional to cbrt(P).
- Example: halving power per core gives cbrt(1/2) = 0.794, about 0.8, so 3.8 GHz becomes about 3.0 GHz; quartering gives about 0.63.

### Directory-based coherence (L22)
See Directory-based coherence (L19).

### Directory-replacement miss
A cache miss caused by a partial directory evicting an entry and invalidating the private-cache copies it tracked. It is neither true sharing nor a lack of cache space, so it fits none of the four usual categories (compulsory, capacity, conflict, coherence). The lecture does not name it; this name describes it.

### Distributed LLC
A last level cache that is logically one shared cache but physically split into disjoint slices, one per tile. Each block lives in exactly one slice, so no capacity is lost to replicas.
- Formula: L3 size = number of cores x L3 slice size.
- Example: 4 tiles with 1 MB slices give a 4 MB L3; 16 tiles give 16 MB.
- Each slice has its own entry point, so LLC requests spread across many mesh links instead of converging on one.
- Contrast: monolithic LLC.

### Dynamic power (L22)
See Dynamic power (L01).

### Entry point (cache)
The place where an address goes into a cache and data comes out. It sits at one location in the on-chip network, so a cache with a single entry point concentrates all its requests on the links next to it, creating a hot spot.

### Flattened butterfly
An advanced point-to-point network topology. It adds links beyond those of a mesh and is fancier than a torus, but still reasonable to build on a chip.

### Hardware thread
A thread context the hardware can run at once, as counted by the OS. The total is chips x cores per chip x SMT threads per core.
- Example: 2 sockets x 4 cores x 2-way SMT = 16 hardware threads, which a simple OS treats as 16 equivalent cores.

### Home node
The tile that holds a block's directory entry. In a many-core chip it is the same tile that holds the block's LLC slice, with the directory slice next to the LLC slice.
- When the directory shows no private cache holds the block, the next step is an LLC fetch in the same tile, so co-locating them removes a network round trip.

### Last level cache (LLC) (L22)
See Last level cache (LLC) (L14).

### LLC slice
One disjoint piece of a distributed LLC, placed in one tile with its own entry point. A fixed function of the address (block or page interleaving) picks the slice that owns a block, so every core computes the same answer.

### Many-core processor
A chip with a large number of cores. Its challenges are coherence traffic, off-chip traffic, directory size, the fixed power budget, and OS confusion about topology; only the last fix is in software.
- Fixes, in order: scalable network with directory coherence; large shared distributed LLC; distributed partial directory; turbo; topology-aware OS.

### Mesh
A point-to-point network in which each tile is linked only to its adjacent tiles. Messages travel hop by hop, and different tile pairs use different links at once, so total throughput is several times that of one link.
- Links are short and fast, and they never cross, so the layout is flat and easy to manufacture.
- Adding cores adds links, so capacity scales with demand, though per-link load creeps up as paths grow longer.
- Example: a 2x2 mesh with each core sending 10M messages/s round-robin to the others loads each link with 4/3 x 10M = 13.3M messages/s, under a 20M limit, so it does not saturate: a 2x speedup over a 20M bus.
- Contrast: bus.

### Monolithic LLC
A last level cache built as one large array. It is slow, because large arrays take longer to access, and it has a single entry point that every core's L2 misses converge on, creating a network hot spot that worsens with core count.
- Contrast: distributed LLC.

### Network on a chip (NoC)
An on-chip interconnect for many cores whose total throughput grows with the number of cores. It replaces the shared bus, which saturates.
- Examples: mesh, torus, flattened butterfly.

### Off-chip traffic
Memory requests that leave the chip. The miss rate per core stays roughly constant, so total misses, and requests to memory, grow in proportion to core count, while pin count and off-chip bandwidth grow much more slowly.
- Example: doubling cores with about 10% more pins raises demand per unit of bandwidth by about 2 / 1.1 = 1.82x.
- Pins must stay physically large to survive being plugged and unplugged, which caps how many fit.
- Fix: a large, shared, distributed LLC.

### Optimal core count (power budget)
Under a fixed power budget, the core count that best balances per-core clock frequency against the parallelism the program offers. Past it, extra cores slow the whole run more than their extra parallelism speeds it up.
- Example: 100 W, 5 GHz single core, 100 s; parallelism 1/2/3/4 for 20/30/40/10% of the run. 2 cores at 4 GHz take 0.60 x 100 x 1.25 = 75 s; 4 cores at 3.2 GHz take 0.508 x 100 x 1.5625 = 79.4 s.

### Page interleaving
A distributed LLC mapping that picks the slice by the low bits of the page number, so all blocks of a page share one slice. The OS, which already chooses page frames, can pick frames that map to the slice of the core using them, for example a thread's stack in its own tile, making LLC accesses mostly local.
- Contrast: block interleaving, which spreads every page over every slice.

### Partial directory
An on-chip directory with a fixed, limited number of entries that allocates an entry only for a block with at least one presence bit set, i.e. a block that may be in some tile's private L1 or L2. Blocks held only in the LLC or memory get no entry; absence means no sharers.
- Its size is bounded by total private cache capacity, not memory size, so it fits on chip where a full per-block directory cannot.
- When full, it evicts an entry by a replacement policy such as LRU: invalidate every tile whose presence bit is set, then drop the entry and install the new one with the requester's bit set.
- Contrast: a traditional directory, with one entry per memory block (billions of entries).

### Point-to-point network
A network built from dedicated links between pairs of nodes rather than one shared medium.
- Examples: mesh (flattest, easiest to build), torus, flattened butterfly.
- Contrast: bus.

### Power budget
The fixed power a chip may consume, split among its cores. More cores means less power per core, hence lower voltage and frequency per core, so a single-threaded program runs slower on a chip with more cores.
- Example: one core at 100 W runs 3.8 GHz; two cores at 50 W each run about 3.0 GHz.

### Presence bit (P) (L22)
See Presence bit (P) (L19).

### Tile
A repeated unit of a many-core chip placed on the on-chip network. At minimum it is one core with its L1 cache; in a full many-core design it holds a core, private L1 and L2 caches, one LLC slice, and one directory slice.

### Topology-aware thread mapping
An OS scheduling policy that places threads using knowledge of which hardware threads are SMT siblings and which cores share a chip, to reduce competition for caches and pipelines.
- Order: one thread per chip first (each chip adds its own LLC capacity), then one per core within each chip, and only then two threads on one core via SMT.
- Example: 3 threads on 2 chips x 4 cores x 2-way SMT go to chip 0 core 0, chip 1 core 0, chip 0 core 1. A topology-blind OS might fill slots 0 to 2, putting two threads on one core and leaving chip 1 idle.
- Most well-known operating systems, such as Windows and Linux, detect the topology and schedule this way.

### Torus
A mesh whose edge tiles are also linked to the tiles on the opposite edge, wrapping around horizontally and vertically. The wraparound links cross the grid, so its layout is less flat than a mesh.

### Turbo mode
Intel's name for raising the voltage and frequency of the active cores when few cores are busy, so they spend the power the idle cores leave unused. The aim is to use the full chip budget at every moment. The limit is heat spreading across the die, not total power.
- Example: laptop i7-4702MQ, 37 W, 4 cores at 2.2 GHz, turbo 3.2 GHz: 1.45x clock, about 3x power (27.75 W of 37 W). Beyond 3x the hot spot around the boosted core becomes the limit.
- Example: desktop i7-4771, 84 W, 4 cores at 3.5 GHz, turbo 3.9 GHz: 1.11x clock, 1.38x power (about 29 W vs 21 W). It already runs near its safe temperature, leaving little headroom.
- Low-power chips run well below their physical limits and get the larger relative boost.
