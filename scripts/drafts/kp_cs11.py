# -*- coding: utf-8 -*-
"""KP (KPTBB) Computer Science 11 — English only. Written by PaperBank in our own words from the KPTBB Computer Science 11.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans).
ERQs are whole 8-mark questions, so every LONG item uses part "a". Numericals checked with Python."""

SECS = {
 "1.1": "Computer Hardware", "1.2": "System Software", "1.3": "Application Software", "1.4": "Language Translators",
 "2.1": "Memory Units", "2.2": "Main Memory (RAM and ROM)", "2.3": "Cache and Virtual Memory", "2.4": "Secondary Storage",
 "3.1": "Components of CPU", "3.2": "CPU Registers", "3.3": "Instruction (Machine) Cycle", "3.4": "CPU Performance and Architecture",
 "4.1": "Motherboard", "4.2": "BIOS and Booting", "4.3": "Ports and Connectors", "4.4": "Expansion Slots and Cards", "4.5": "System Buses",
 "5.1": "Data Communication", "5.2": "OSI Reference Model", "5.3": "TCP/IP Protocol Suite", "5.4": "Network Protocols", "5.5": "IP Addressing",
 "6.1": "Wireless Media", "6.2": "Mobile Communication", "6.3": "Global Positioning System (GPS)", "6.4": "Bluetooth and Wi-Fi",
 "7.1": "Database Concepts", "7.2": "Keys and Relationships", "7.3": "Entity Relationship Model", "7.4": "Normalization",
 "8.1": "Tables and Field Properties", "8.2": "Table Relationships", "8.3": "Queries", "8.4": "Forms and Reports", "8.5": "SQL Basics",
}

U = {}

# ---------------------------------------------------------------- 1 Overview of Computer System
U[1] = dict(MCQ=[
 ("1.2", "easy", "Which software manages computer hardware and provides a platform for running other programs?",
  ["Operating system", "Word processor", "Spreadsheet", "Web browser"],
  "The operating system is system software that controls the hardware and runs application programs."),
 ("1.3", "easy", "Software developed specially to meet the needs of one particular organization is called:",
  ["Custom (tailor-made) software", "Packaged software", "Utility software", "Firmware"],
  "Custom software is written to the exact requirements of a single user or organization."),
 ("1.4", "medium", "Which translator converts a whole high-level program into machine code before the program is run?",
  ["Compiler", "Interpreter", "Assembler", "Loader"],
  "A compiler translates the complete source program into object code in one go."),
 ("1.2", "medium", "Antivirus, file compression and disk defragmenter programs are examples of:",
  ["Utility programs", "Application packages", "Device drivers", "Language translators"],
  "Utility programs are system software that maintain and protect the computer."),
 ("1.1", "easy", "Which of the following is an output device?",
  ["Plotter", "Scanner", "Joystick", "Light pen"],
  "A plotter produces drawings on paper, so it is an output device."),
 ("1.3", "hard", "Software that can be used free for a trial period, after which the user is expected to pay, is called:",
  ["Shareware", "Freeware", "Open-source software", "Public-domain software"],
  "Shareware is distributed on a try-before-you-buy basis."),
], SHORT=[
 ("1.2", "easy", "Differentiate between system software and application software.",
  "System software controls and manages the computer hardware and provides a platform for other programs, e.g. operating system, utilities and device drivers. "
  "Application software is used to perform a specific task for the user, e.g. word processing, spreadsheets or payroll. "
  "System software runs in the background and is needed for the computer to work; application software runs on top of system software."),
 ("1.2", "medium", "What is a device driver? Why is it needed?",
  "A device driver is a small system program that allows the operating system to communicate with a particular hardware device such as a printer or graphics card. "
  "It translates general OS commands into the specific commands understood by that device. Without the correct driver, the operating system cannot use the device properly."),
 ("1.4", "medium", "Differentiate between a compiler and an interpreter.",
  "A compiler translates the whole high-level program into machine code at once and produces an object (executable) file; errors are reported after the whole program is checked. "
  "An interpreter translates and executes the program one statement at a time and stops at the first error. "
  "Compiled programs run faster, while interpreted programs are easier to debug but must be translated every time they run."),
 ("1.3", "easy", "What is general-purpose application software? Give two examples.",
  "General-purpose (packaged) application software can be used for many common tasks by a wide range of users and is sold ready-made. "
  "Examples are word processors (MS Word), spreadsheets (MS Excel), presentation software (PowerPoint) and database packages (MS Access)."),
 ("1.1", "medium", "Name the main functional units of a computer system and state the function of each.",
  "Input unit: accepts data and instructions from the user (keyboard, mouse). Central processing unit: processes the data and controls all other units. "
  "Memory/storage unit: holds data and programs temporarily (RAM) or permanently (hard disk). Output unit: presents the results to the user (monitor, printer)."),
], LONG=[
 ("1.3", "medium", "a",
  "What is application software? Describe general-purpose, special-purpose and custom (tailor-made) application software with examples. "
  "Also give two advantages and two disadvantages of custom software compared with packaged software.",
  "Application software: programs that help the user perform specific tasks, running on top of the operating system.\n"
  "1. General-purpose (packaged) software: ready-made software usable for many tasks by many users, e.g. word processor, spreadsheet, presentation and DBMS packages (MS Word, Excel, PowerPoint, Access).\n"
  "2. Special-purpose software: designed for one particular kind of task, e.g. accounting packages, hospital management systems, graphics and image-editing software, web browsers, games.\n"
  "3. Custom (tailor-made/bespoke) software: written by programmers for the exact needs of one organization, e.g. a bank's account system, a university's admission or result system.\n"
  "Advantages of custom software: fits the organization's requirements exactly; can be changed and extended as needs grow; developer support is available.\n"
  "Disadvantages: expensive to develop; takes a long time to build and test; may contain more bugs because few people use it; depends on the developer for maintenance.\n"
  "Packaged software is cheaper, available immediately and well tested, but may not fit all requirements."),
 ("1.2", "medium", "a",
  "What is system software? Explain its main types: (i) operating system, (ii) utility programs, (iii) device drivers and (iv) language translators. "
  "List four functions of an operating system.",
  "System software: programs that control and manage the computer hardware and provide a base for application software.\n"
  "(i) Operating system: the main system program that manages hardware and software resources, e.g. Windows, Linux, macOS, Android.\n"
  "(ii) Utility programs: perform maintenance tasks, e.g. antivirus, backup, disk cleanup, defragmenter, file compression.\n"
  "(iii) Device drivers: let the OS communicate with specific hardware devices such as printers, scanners, sound and graphics cards.\n"
  "(iv) Language translators: convert programs written in assembly or high-level languages into machine code (assembler, compiler, interpreter).\n"
  "Functions of an operating system: processor (process) management; memory management; file management; device (I/O) management; "
  "providing a user interface; security and access control; error detection."),
 ("1.4", "hard", "a",
  "(i) What is a language translator? Explain the working of an assembler, a compiler and an interpreter. "
  "(ii) Differentiate between source code and object code.",
  "(i) A language translator is system software that converts a program written in a programming language into machine language (0s and 1s) that the CPU understands.\n"
  "Assembler: translates assembly-language programs (mnemonics such as MOV, ADD) into machine code; each mnemonic becomes one machine instruction.\n"
  "Compiler: translates the whole high-level program (e.g. C++) into machine code at once, lists all errors after translation, and produces an executable file that runs without the compiler; compiled programs execute quickly.\n"
  "Interpreter: translates and executes a high-level program line by line (e.g. Python, BASIC), stops at the first error, produces no separate object file and must translate the program every time it runs, so execution is slower but debugging is easier.\n"
  "(ii) Source code is the program written by the programmer in a programming language; it is readable by humans and is the input to the translator. "
  "Object code is the machine-language output produced by the translator; it is understood by the computer but not easily by humans."),
])

# ---------------------------------------------------------------- 2 Computer Memory
U[2] = dict(MCQ=[
 ("2.1", "easy", "One kilobyte (KB) is equal to:",
  ["1024 bytes", "1000 bits", "1024 bits", "100 bytes"],
  "1 KB = 2¹⁰ = 1024 bytes."),
 ("2.2", "easy", "Which memory loses its contents when the power is switched off?",
  ["RAM", "ROM", "Hard disk", "Flash drive"],
  "RAM is volatile memory."),
 ("2.2", "medium", "Which type of RAM must be refreshed thousands of times per second to keep its data?",
  ["DRAM", "SRAM", "EEPROM", "PROM"],
  "DRAM stores bits as charges in capacitors that leak, so it needs constant refreshing."),
 ("2.3", "medium", "Cache memory is placed between:",
  ["The CPU and main memory", "Main memory and the hard disk", "The keyboard and the CPU", "The monitor and the graphics card"],
  "Cache keeps frequently used data close to the CPU to reduce waiting for slower RAM."),
 ("2.2", "hard", "Which type of ROM can be erased electrically and reprogrammed without removing it from the circuit?",
  ["EEPROM", "EPROM", "PROM", "Mask ROM"],
  "EEPROM is electrically erasable; EPROM needs ultraviolet light to erase."),
 ("2.4", "medium", "Which secondary storage device has no moving parts?",
  ["Solid-state drive", "Hard disk drive", "DVD drive", "Magnetic tape drive"],
  "An SSD stores data in flash memory chips, so it has no moving parts."),
], SHORT=[
 ("2.2", "easy", "Differentiate between RAM and ROM.",
  "RAM (Random Access Memory) is volatile read/write memory that holds the programs and data currently in use; its contents are lost when power is off. "
  "ROM (Read Only Memory) is non-volatile memory whose contents are written by the manufacturer and normally only read; it keeps data without power. "
  "RAM is used as the main working memory, while ROM stores permanent start-up instructions such as the BIOS."),
 ("2.3", "medium", "What is cache memory? How does it speed up processing?",
  "Cache is a small, very fast memory (usually SRAM) placed between the CPU and main memory, often inside the processor in levels L1, L2 and L3. "
  "It keeps copies of the data and instructions the CPU uses most often. When the CPU finds the needed item in cache (a cache hit), it does not have to wait for slower RAM, so programs run faster."),
 ("2.3", "medium", "What is virtual memory?",
  "Virtual memory is a technique in which the operating system uses part of the hard disk (page file or swap space) as an extension of RAM. "
  "When RAM is full, inactive pages of programs are moved to the disk and brought back when needed. "
  "It allows larger or more programs to run than the physical RAM could hold, but it is slower than real RAM."),
 ("2.1", "medium", "A computer has 2 GB of RAM. Express this capacity in megabytes and in bytes.",
  "1 GB = 1024 MB, so 2 GB = 2 × 1024 = 2048 MB.\n1 MB = 1024 × 1024 bytes, so 2 GB = 2 × 1024 × 1024 × 1024 = 2,147,483,648 bytes."),
 ("2.4", "easy", "Differentiate between primary memory and secondary memory.",
  "Primary memory (RAM, ROM, cache) is directly accessed by the CPU; it is fast, costly and limited in size, and RAM is volatile. "
  "Secondary memory (hard disk, SSD, USB flash drive, optical disc) is not directly accessed by the CPU; it is slower, cheaper per byte, has large capacity and stores data permanently."),
], LONG=[
 ("2.3", "hard", "a",
  "(i) What is meant by memory hierarchy? Explain the levels of the memory hierarchy (registers, cache, main memory and secondary storage) and compare them in terms of speed, cost and capacity. "
  "(ii) How many files of 3.5 MB each can be stored on a 16 GB USB flash drive? (Take 1 GB = 1024 MB.)",
  "(i) Memory hierarchy is the arrangement of storage devices in levels according to speed, cost per bit and capacity, so that the system gets high speed at a reasonable cost.\n"
  "1. Registers: inside the CPU; fastest and most expensive; very small (a few bytes each).\n"
  "2. Cache memory (L1, L2, L3): very fast SRAM close to or inside the CPU; costly; small (KB to a few MB).\n"
  "3. Main memory (RAM): holds running programs and data; slower than cache, cheaper; capacity in GB.\n"
  "4. Secondary storage (HDD, SSD, optical, tape): slowest, cheapest per byte, largest (hundreds of GB to TB), non-volatile.\n"
  "Moving down the hierarchy: speed decreases, cost per bit decreases, capacity increases, and access by the CPU becomes less direct.\n"
  "(ii) 16 GB = 16 × 1024 = 16384 MB. Number of files = 16384 ÷ 3.5 = 4681.1, so 4681 complete files can be stored."),
])

# ---------------------------------------------------------------- 3 Central Processing Unit
U[3] = dict(MCQ=[
 ("3.1", "easy", "Which part of the CPU performs arithmetic and logical operations?",
  ["Arithmetic logic unit", "Control unit", "Program counter", "Cache memory"],
  "The ALU carries out calculations and comparisons."),
 ("3.2", "easy", "Which register holds the address of the next instruction to be fetched?",
  ["Program counter", "Instruction register", "Accumulator", "Memory data register"],
  "The program counter points to the next instruction in memory."),
 ("3.2", "medium", "The register that holds the data just read from memory, or about to be written to memory, is the:",
  ["Memory data register", "Memory address register", "Program counter", "Instruction register"],
  "The MDR (memory buffer register) temporarily holds data moving to or from memory."),
 ("3.3", "medium", "In which step of the machine cycle does the control unit interpret the instruction?",
  ["Decode", "Fetch", "Execute", "Store"],
  "During decode the control unit works out what operation the instruction requires."),
 ("3.4", "hard", "A processor with a clock speed of 2 GHz completes one clock cycle in:",
  ["0.5 ns", "2 ns", "0.2 ns", "5 ns"],
  "Cycle time = 1 ÷ (2 × 10⁹ Hz) = 0.5 × 10⁻⁹ s = 0.5 ns."),
 ("3.1", "medium", "Which component of the CPU directs the flow of data and sends timing and control signals to other parts?",
  ["Control unit", "Arithmetic logic unit", "Accumulator", "Status register"],
  "The control unit coordinates and controls all operations of the computer."),
], SHORT=[
 ("3.1", "easy", "State the functions of the ALU and the control unit.",
  "The ALU (arithmetic logic unit) performs arithmetic operations such as addition and subtraction and logical operations such as comparison (>, <, =), AND, OR and NOT. "
  "The control unit fetches and decodes instructions, generates timing and control signals, and directs the movement of data between memory, the ALU, registers and I/O devices."),
 ("3.2", "medium", "What is the flags (status) register? Name any two flags.",
  "The flags or status register is a special CPU register whose individual bits show the condition of the result of the last ALU operation. "
  "Common flags are the zero flag (set when the result is zero), carry flag (set when there is a carry out of the most significant bit), sign flag (set when the result is negative) and overflow flag. "
  "Branch instructions test these flags to make decisions."),
 ("3.2", "medium", "Differentiate between general-purpose and special-purpose registers.",
  "General-purpose registers (such as AX, BX, CX, DX) can be used by the programmer to hold data, operands and intermediate results of any calculation. "
  "Special-purpose registers have a fixed job in the CPU, e.g. the program counter holds the next instruction address, the instruction register holds the current instruction, and MAR/MDR are used for memory access."),
 ("3.4", "hard", "Differentiate between RISC and CISC processors.",
  "A RISC (Reduced Instruction Set Computer) processor has a small set of simple, fixed-length instructions that usually execute in one clock cycle, many registers and uses pipelining well, e.g. ARM processors. "
  "A CISC (Complex Instruction Set Computer) processor has a large set of complex, variable-length instructions, some taking many cycles, and needs fewer instructions per program, e.g. Intel x86 processors."),
 ("3.4", "hard", "A CPU runs at 3.2 GHz and each instruction takes 4 clock cycles on average. How many instructions can it execute per second?",
  "Clock cycles per second = 3.2 GHz = 3.2 × 10⁹.\nInstructions per second = 3.2 × 10⁹ ÷ 4 = 8 × 10⁸ = 800 million instructions per second (800 MIPS)."),
], LONG=[
 ("3.2", "medium", "a",
  "What are CPU registers? Explain the function of the following registers: program counter (PC), instruction register (IR), memory address register (MAR), "
  "memory data register (MDR), accumulator (AC) and flags (status) register.",
  "Registers are small, very high-speed storage locations inside the CPU that temporarily hold data, instructions and addresses being processed. They are the fastest memory in the computer, and their size (e.g. 32 or 64 bits) is related to the word size of the CPU.\n"
  "Program counter (PC): holds the memory address of the next instruction to be fetched; it is incremented after each fetch or changed by a jump.\n"
  "Instruction register (IR): holds the instruction currently being decoded and executed.\n"
  "Memory address register (MAR): holds the address of the memory location to be read from or written to; it is connected to the address bus.\n"
  "Memory data register (MDR/MBR): holds the data or instruction that has just been read from memory or is about to be written to memory; it is connected to the data bus.\n"
  "Accumulator (AC): a general working register that holds one operand and the result of ALU operations.\n"
  "Flags/status register: its bits (zero, carry, sign, overflow, etc.) show the state of the last ALU result and are used for decisions and branching."),
 ("3.3", "medium", "a",
  "What is the instruction (machine) cycle? Explain the fetch, decode and execute steps, showing how the PC, MAR, MDR and IR are used in each step.",
  "The instruction cycle is the sequence of steps the CPU repeats to carry out each instruction of a program.\n"
  "1. Fetch: the address in the PC is copied to the MAR and placed on the address bus; the control unit sends a read signal; the instruction at that address comes over the data bus into the MDR; it is then copied to the IR; the PC is incremented to point to the next instruction.\n"
  "2. Decode: the control unit examines the instruction in the IR, separates the opcode (operation) from the operand (data or address), and works out which circuits and data are needed; if an operand is in memory its address is placed in the MAR and the data is loaded into the MDR.\n"
  "3. Execute: the control unit sends signals so that the operation is carried out, e.g. the ALU adds two values, data is moved between registers, or a jump changes the PC; the result is stored in the accumulator, a register or memory, and flags are updated.\n"
  "The cycle then repeats with the next instruction until the program ends or a halt instruction is reached. Interrupts are checked at the end of each cycle."),
 ("3.4", "hard", "a",
  "(i) Describe the main components of the CPU. (ii) Explain any four factors that affect the performance of a CPU. "
  "(iii) Find the time of one clock cycle of a 2.5 GHz processor.",
  "(i) Components: Arithmetic logic unit (ALU) performs arithmetic and logical operations; Control unit (CU) fetches and decodes instructions and controls all parts with timing signals; "
  "Registers are fast storage locations inside the CPU holding data, instructions and addresses; most processors also have on-chip cache memory.\n"
  "(ii) Factors affecting performance:\n"
  "1. Clock speed: measured in GHz; a higher clock speed means more cycles and more instructions per second.\n"
  "2. Number of cores: a multi-core CPU can run several instructions or tasks in parallel.\n"
  "3. Cache size: more cache means more cache hits and less waiting for slower RAM.\n"
  "4. Word size/register size: a 64-bit CPU processes more bits in one operation than a 32-bit CPU.\n"
  "5. Bus width: a wider data bus moves more data per transfer; a wider address bus can address more memory.\n"
  "(iii) Cycle time = 1 ÷ frequency = 1 ÷ (2.5 × 10⁹ Hz) = 4 × 10⁻¹⁰ s = 0.4 ns."),
])

# ---------------------------------------------------------------- 4 Inside System Unit
U[4] = dict(MCQ=[
 ("4.1", "easy", "The main circuit board that connects all the components of a computer is the:",
  ["Motherboard", "Expansion card", "Power supply unit", "Hard disk"],
  "All parts connect to and communicate through the motherboard."),
 ("4.2", "easy", "The BIOS program is stored in:",
  ["A ROM or flash chip on the motherboard", "RAM", "The hard disk", "Cache memory"],
  "BIOS is firmware stored in non-volatile ROM/flash memory so it is available at power-on."),
 ("4.2", "medium", "The self-test that the BIOS runs to check the hardware when a computer is switched on is called:",
  ["POST", "CMOS", "UEFI", "DMA"],
  "POST stands for Power-On Self-Test."),
 ("4.3", "medium", "Which port carries both digital video and audio to a monitor or television?",
  ["HDMI", "PS/2", "RJ-45", "VGA"],
  "HDMI carries digital video and audio in one cable; VGA carries analogue video only."),
 ("4.4", "medium", "A modern graphics card is usually installed in which slot?",
  ["PCI Express x16", "ISA", "SATA", "DIMM"],
  "PCI Express x16 slots give the high bandwidth needed by graphics cards."),
 ("4.5", "hard", "Which bus is one-way, carrying addresses only from the CPU to memory and I/O devices?",
  ["Address bus", "Data bus", "Control bus", "Expansion bus"],
  "The CPU places addresses on the address bus, so it is unidirectional."),
], SHORT=[
 ("4.2", "easy", "What is BIOS? State its functions.",
  "BIOS (Basic Input Output System) is firmware stored in a ROM/flash chip on the motherboard. "
  "When the computer is switched on it performs the POST to check hardware, initializes devices, loads the boot loader of the operating system from the boot device into RAM, "
  "and provides a setup program for hardware settings such as date, time and boot order."),
 ("4.3", "medium", "Differentiate between serial and parallel ports.",
  "A serial port sends data one bit at a time over a single line; it needs fewer wires and works well over longer distances (e.g. the old COM port; USB is also serial). "
  "A parallel port sends several bits (usually 8) at the same time over separate lines; it was used for older printers and is limited to short cables because signals can get out of step."),
 ("4.4", "easy", "What is an expansion slot? Name two types of expansion slots.",
  "An expansion slot is a socket on the motherboard into which an expansion card can be inserted to add new features, such as a graphics card, sound card or network card. "
  "Types include PCI, PCI Express (PCIe), AGP (older graphics) and ISA (very old)."),
 ("4.5", "medium", "Name the three types of system bus and state the function of each.",
  "Data bus: carries data between the CPU, memory and I/O devices; it is bidirectional. "
  "Address bus: carries the address of the memory location or device the CPU wants to access; it is unidirectional. "
  "Control bus: carries control and timing signals such as read, write, clock and interrupt requests."),
 ("4.5", "hard", "A computer has a 32-bit address bus. What is the maximum amount of memory it can address (one byte per address)?",
  "Number of addresses = 2³² = 4,294,967,296.\nWith one byte per address, memory = 4,294,967,296 bytes = 4,294,967,296 ÷ 1024³ = 4 GB."),
], LONG=[
 ("4.1", "medium", "a",
  "(i) Describe the main components found on a motherboard. (ii) Explain the booting process of a computer.",
  "(i) Components of a motherboard:\n"
  "CPU socket: holds the processor. Memory (DIMM) slots: hold RAM modules. Chipset: controls communication between the CPU, memory and peripherals. "
  "BIOS/UEFI chip: firmware for start-up. CMOS battery: keeps the clock and BIOS settings when power is off. "
  "Expansion slots (PCIe): for graphics, sound and network cards. Storage connectors (SATA, M.2): for hard disks and SSDs. "
  "Power connectors: receive power from the PSU. Back-panel ports: USB, HDMI, audio, Ethernet. Buses: printed circuit lines connecting all parts.\n"
  "(ii) Booting process:\n"
  "1. When power is switched on, the power supply sends power to the motherboard and the CPU starts executing the BIOS from ROM.\n"
  "2. The BIOS performs the POST to check the CPU, RAM, keyboard and other hardware; errors are shown by messages or beep codes.\n"
  "3. The BIOS reads the boot order from CMOS settings and looks for a bootable device (hard disk, USB, DVD).\n"
  "4. It loads the boot loader from the boot sector of that device into RAM.\n"
  "5. The boot loader loads the operating system kernel into RAM; the OS loads drivers and start-up programs and shows the login screen or desktop.\n"
  "Cold booting starts from power off; warm booting is restarting a computer that is already on."),
])

# ---------------------------------------------------------------- 5 Network Communication and Protocols
U[5] = dict(MCQ=[
 ("5.1", "easy", "Which transmission mode allows data to flow in both directions, but only one direction at a time?",
  ["Half duplex", "Simplex", "Full duplex", "Broadcast"],
  "In half duplex both sides can send, but not at the same time, as in a walkie-talkie."),
 ("5.2", "easy", "How many layers are there in the OSI reference model?",
  ["Seven", "Four", "Five", "Six"],
  "The OSI model has seven layers, from physical to application."),
 ("5.3", "medium", "In the TCP/IP model, which layer is responsible for logical addressing and routing of packets?",
  ["Internet layer", "Application layer", "Transport layer", "Network access layer"],
  "The internet layer uses IP addresses to route packets between networks."),
 ("5.4", "easy", "Which protocol is used to send e-mail from a client to a mail server?",
  ["SMTP", "POP3", "FTP", "HTTP"],
  "SMTP sends mail; POP3 and IMAP are used to receive it."),
 ("5.4", "medium", "Which protocol translates domain names such as www.example.com into IP addresses?",
  ["DNS", "DHCP", "ARP", "FTP"],
  "The Domain Name System maps names to IP addresses."),
 ("5.3", "medium", "Which transport-layer protocol is connectionless and does not guarantee delivery of data?",
  ["UDP", "TCP", "IP", "HTTP"],
  "UDP sends datagrams without setting up a connection or acknowledging receipt."),
 ("5.5", "hard", "How many usable host addresses are available in a network with subnet mask 255.255.255.0?",
  ["254", "256", "255", "252"],
  "8 host bits give 2⁸ = 256 addresses, minus the network and broadcast addresses = 254."),
], SHORT=[
 ("5.1", "easy", "Name the basic components of a data communication system.",
  "The five components are: message (the data to be sent), sender (the device that sends it), receiver (the device that receives it), "
  "transmission medium (the physical or wireless path such as cable or radio waves) and protocol (the set of rules that both sides follow)."),
 ("5.3", "medium", "Differentiate between TCP and UDP.",
  "TCP (Transmission Control Protocol) is connection-oriented: it sets up a connection, numbers the segments, uses acknowledgements and resends lost data, so delivery is reliable and in order, e.g. web pages, e-mail, file transfer. "
  "UDP (User Datagram Protocol) is connectionless: it sends datagrams without acknowledgements, so it is faster with less overhead but unreliable, e.g. video streaming, online games, voice calls, DNS queries."),
 ("5.4", "easy", "What is a protocol? Why are protocols needed in networks?",
  "A protocol is a set of rules that governs how data is formatted, transmitted, received and checked between devices on a network. "
  "Protocols are needed so that devices made by different companies and running different software can understand each other, and so that errors, addressing and flow of data are handled in an agreed way. Examples are TCP, IP, HTTP and FTP."),
 ("5.5", "medium", "Differentiate between IPv4 and IPv6.",
  "IPv4 addresses are 32 bits long, written as four decimal numbers separated by dots (e.g. 192.168.1.10), giving about 4.3 billion addresses. "
  "IPv6 addresses are 128 bits long, written as eight groups of hexadecimal digits separated by colons (e.g. 2001:db8::1), giving a vastly larger address space. "
  "IPv6 was introduced because IPv4 addresses were running out; it also has a simpler header and built-in security support."),
 ("5.1", "hard", "A 50 MB file is sent over a link of 20 Mbps. Find the time taken, ignoring overheads. (Take 1 byte = 8 bits and 1 MB = 8 Mb.)",
  "File size in bits = 50 MB × 8 = 400 Mb.\nTime = data ÷ rate = 400 Mb ÷ 20 Mbps = 20 s."),
], LONG=[
 ("5.3", "medium", "a",
  "Describe the TCP/IP protocol suite. Explain the function of each of its four layers and name the important protocols that work at each layer.",
  "TCP/IP is the set of protocols on which the Internet is based. It is named after its two main protocols, TCP and IP, and has four layers:\n"
  "1. Application layer: provides network services directly to user programs, such as web browsing, e-mail and file transfer. "
  "Protocols: HTTP/HTTPS (web), FTP (file transfer), SMTP (sending mail), POP3/IMAP (receiving mail), DNS (name resolution), DHCP (automatic IP assignment), Telnet/SSH (remote login).\n"
  "2. Transport layer: provides end-to-end communication between processes on the two hosts; splits data into segments, uses port numbers, and handles error and flow control. "
  "Protocols: TCP (reliable, connection-oriented) and UDP (fast, connectionless).\n"
  "3. Internet layer: gives logical (IP) addresses to packets and routes them across different networks to the destination. Protocols: IP (IPv4/IPv6), ICMP (error and diagnostic messages, used by ping), ARP (finds the MAC address for an IP address).\n"
  "4. Network access (link) layer: deals with the physical sending of frames over the medium, MAC addressing and the hardware. Technologies: Ethernet, Wi-Fi, PPP.\n"
  "Data moves down the layers at the sender, each layer adding its header (encapsulation), and up the layers at the receiver, where headers are removed."),
 ("5.4", "medium", "a",
  "(i) Explain the following protocols: HTTP, FTP, SMTP, POP3, DNS and DHCP. (ii) How is HTTPS different from HTTP?",
  "(i) HTTP (HyperText Transfer Protocol): used by web browsers and web servers to request and transfer web pages and other resources.\n"
  "FTP (File Transfer Protocol): used to upload and download files between a client and a server, often with a username and password.\n"
  "SMTP (Simple Mail Transfer Protocol): used to send e-mail from a client to a mail server and between mail servers.\n"
  "POP3 (Post Office Protocol 3): used by an e-mail client to download messages from the mail server to the user's device (usually removing them from the server).\n"
  "DNS (Domain Name System): converts human-readable domain names into IP addresses so that computers can locate each other.\n"
  "DHCP (Dynamic Host Configuration Protocol): automatically assigns an IP address, subnet mask, default gateway and DNS server to a device when it joins a network.\n"
  "(ii) HTTPS is HTTP made secure with SSL/TLS encryption. Data between the browser and server is encrypted, so it cannot be read or changed by others, and the server's identity is checked with a digital certificate. "
  "HTTP uses port 80 and sends data as plain text; HTTPS uses port 443 and is used for logins, banking and online shopping."),
 ("5.2", "hard", "a",
  "Explain the seven layers of the OSI reference model with the function of each layer. Also give two differences between the OSI model and the TCP/IP model.",
  "The OSI (Open Systems Interconnection) model, developed by ISO, divides network communication into seven layers:\n"
  "7. Application: provides network services to the user's applications (e-mail, file transfer, web).\n"
  "6. Presentation: translates data formats, and performs encryption/decryption and compression.\n"
  "5. Session: establishes, manages and ends sessions (dialogues) between applications; adds checkpoints for recovery.\n"
  "4. Transport: end-to-end delivery between processes; segmentation, error control, flow control (TCP, UDP).\n"
  "3. Network: logical addressing and routing of packets between networks (IP; routers work here).\n"
  "2. Data link: framing, physical (MAC) addressing and error detection on a single link (switches work here).\n"
  "1. Physical: transmits raw bits over the medium; defines cables, connectors, voltages and signals (hubs work here).\n"
  "Differences: OSI has seven layers while TCP/IP has four; OSI is a theoretical reference model while TCP/IP is a practical model used on the Internet; "
  "in TCP/IP the application layer combines the OSI application, presentation and session layers, and the network access layer combines the data link and physical layers."),
])

# ---------------------------------------------------------------- 6 Wireless Communications
U[6] = dict(MCQ=[
 ("6.1", "easy", "Which wireless medium cannot pass through walls and needs a clear line of sight, as in a TV remote control?",
  ["Infrared", "Radio waves", "Cellular signals", "Wi-Fi signals"],
  "Infrared waves are blocked by solid objects and need line of sight."),
 ("6.3", "easy", "GPS works out a receiver's position using signals from:",
  ["Satellites", "Mobile towers only", "Radio stations", "Undersea cables"],
  "GPS receivers use timing signals sent by GPS satellites."),
 ("6.3", "medium", "A GPS receiver needs signals from at least how many satellites to find a 3-D position (latitude, longitude and altitude)?",
  ["Four", "Two", "Three", "Six"],
  "Three satellites fix the position and a fourth corrects the receiver's clock error."),
 ("6.4", "easy", "Bluetooth is mainly used for:",
  ["Short-range wireless links between devices", "Long-distance satellite links", "Wired LAN connections", "Broadcasting television"],
  "Bluetooth connects nearby devices such as phones, headsets and speakers over about 10 m."),
 ("6.2", "medium", "In a cellular network, the area covered by one base station is called a:",
  ["Cell", "Node", "Hotspot", "Domain"],
  "A cellular network divides an area into cells, each served by a base station."),
 ("6.4", "hard", "Wi-Fi networks are based on which IEEE family of standards?",
  ["IEEE 802.11", "IEEE 802.3", "IEEE 802.15", "IEEE 802.16"],
  "Wi-Fi is IEEE 802.11; 802.3 is Ethernet and 802.15 covers Bluetooth-type personal networks."),
], SHORT=[
 ("6.1", "easy", "Give two advantages and two disadvantages of wireless communication.",
  "Advantages: users can move around while staying connected (mobility); no cables are needed, so networks are easy and cheap to set up in difficult places. "
  "Disadvantages: signals can be intercepted, so security is weaker; signals suffer interference and are affected by distance and obstacles, so speed can be lower and less reliable than cables."),
 ("6.4", "medium", "Differentiate between Bluetooth and Wi-Fi.",
  "Bluetooth is a short-range (about 10 m) low-power technology for connecting a few personal devices such as headsets, keyboards and phones, with fairly low data rates. "
  "Wi-Fi is a wireless LAN technology (IEEE 802.11) with a longer range (tens of metres) and much higher data rates, used to connect many devices to a network and the Internet through an access point or router."),
 ("6.1", "medium", "What is a communication satellite? Why are geostationary satellites useful for communication?",
  "A communication satellite is a relay station in orbit that receives signals from an earth station (uplink), amplifies them and sends them back to another place on Earth (downlink). "
  "A geostationary satellite orbits above the equator at about 36,000 km and takes 24 hours per orbit, so it appears fixed over one point. Ground antennas can point at it permanently, and one satellite can cover about a third of the Earth's surface, which suits TV broadcasting and long-distance links."),
 ("6.2", "medium", "Differentiate between 2G and 3G mobile technology.",
  "2G (e.g. GSM) introduced digital voice calls, SMS and very slow data services such as GPRS and EDGE. "
  "3G (e.g. UMTS) provided much faster mobile data, allowing mobile Internet browsing, video calling and multimedia on phones."),
 ("6.4", "hard", "A Wi-Fi signal has a frequency of 2.4 GHz. Find its wavelength. (Speed of radio waves = 3.0 × 10⁸ m s⁻¹.)",
  "λ = c ÷ f = (3.0 × 10⁸ m s⁻¹) ÷ (2.4 × 10⁹ Hz) = 0.125 m = 12.5 cm."),
], LONG=[
 ("6.3", "medium", "a",
  "(i) What is GPS? Explain how GPS finds the position of a receiver and give its uses. "
  "(ii) Describe how cellular mobile communication works, explaining cells, base stations, the mobile switching centre and handoff.",
  "(i) GPS (Global Positioning System) is a satellite-based navigation system that gives the location and time anywhere on Earth. "
  "It has three segments: a constellation of about 24 or more satellites, ground control stations, and user receivers.\n"
  "Working: each satellite continuously broadcasts its position and the exact time. The receiver measures how long each signal takes to arrive and multiplies by the speed of light to find its distance from each satellite. "
  "Using distances from at least four satellites (trilateration), it calculates latitude, longitude and altitude, the fourth satellite correcting clock error.\n"
  "Uses: navigation of vehicles, ships and aircraft; maps and ride-hailing apps; tracking of vehicles and parcels; surveying; time synchronization; emergency rescue.\n"
  "(ii) Cellular communication: the service area is divided into small regions called cells (often drawn as hexagons). "
  "Each cell has a base station (tower with antennas) that communicates with mobiles in that cell by radio. "
  "Neighbouring cells use different frequencies, and distant cells reuse the same frequencies, so many users can be served. "
  "Base stations are connected to a mobile switching centre (MSC), which connects calls between mobiles and to the fixed telephone network and keeps track of users. "
  "Handoff (handover): when a user moves from one cell to another during a call, the call is automatically transferred to the new cell's base station without dropping."),
])

# ---------------------------------------------------------------- 7 Database Fundamentals
U[7] = dict(MCQ=[
 ("7.1", "easy", "Software used to create, manage and access a database is called a:",
  ["DBMS", "Compiler", "Operating system", "Spreadsheet"],
  "A database management system (DBMS) such as MS Access or MySQL manages databases."),
 ("7.2", "easy", "A field that uniquely identifies each record in a table is the:",
  ["Primary key", "Foreign key", "Secondary key", "Composite attribute"],
  "No two records can have the same primary key value."),
 ("7.2", "medium", "The primary key of one table that appears in another table to link the two tables is called a:",
  ["Foreign key", "Candidate key", "Super key", "Alternate key"],
  "A foreign key refers to the primary key of another table."),
 ("7.4", "medium", "A table is in First Normal Form (1NF) when:",
  ["Every field holds only single (atomic) values", "It has no foreign keys", "Every field depends on another non-key field", "It has only one column"],
  "1NF removes repeating groups and multi-valued fields."),
 ("7.4", "hard", "Removing the dependency of a non-key attribute on another non-key attribute (transitive dependency) puts a table into:",
  ["Third Normal Form", "First Normal Form", "Second Normal Form", "Unnormalized form"],
  "3NF requires that no non-key attribute depends transitively on the key."),
 ("7.3", "medium", "In an E-R diagram, an entity set is shown by a:",
  ["Rectangle", "Diamond", "Ellipse", "Double line"],
  "Rectangles are entities, diamonds are relationships and ellipses are attributes."),
], SHORT=[
 ("7.1", "easy", "Give four advantages of a DBMS over a traditional file system.",
  "A DBMS reduces data redundancy because data is stored once and shared; it keeps data consistent; it allows many users to share data at the same time; "
  "it provides security through passwords and access rights; it enforces integrity rules; and it offers backup and recovery and easy querying of data."),
 ("7.1", "medium", "Define data redundancy and data inconsistency.",
  "Data redundancy means the same data is stored in more than one place, wasting storage, e.g. a student's address kept in both the library file and the fee file. "
  "Data inconsistency happens when the copies of the same data do not match, e.g. the address is updated in the fee file but not in the library file. Redundancy often leads to inconsistency."),
 ("7.2", "medium", "Define candidate key and alternate key with an example.",
  "A candidate key is any field (or set of fields) that can uniquely identify each record of a table; a table may have several. "
  "One candidate key is chosen as the primary key, and the remaining candidate keys are called alternate keys. "
  "Example: in a STUDENT table, both RollNo and CNIC can identify a student; if RollNo is chosen as the primary key, CNIC becomes an alternate key."),
 ("7.2", "easy", "Explain the types of relationships between tables with examples.",
  "One-to-one (1:1): one record in table A relates to only one record in table B, e.g. a principal and a school. "
  "One-to-many (1:M): one record in A relates to many in B, e.g. one class has many students. "
  "Many-to-many (M:N): many records in A relate to many in B, e.g. students and courses; it is implemented with a third (junction) table."),
 ("7.4", "medium", "What is normalization? State two of its benefits.",
  "Normalization is the process of organizing the fields and tables of a relational database by splitting large tables into smaller related tables according to rules called normal forms (1NF, 2NF, 3NF). "
  "Benefits: it reduces data redundancy and saves storage; it removes insertion, update and deletion anomalies, so data stays consistent."),
], LONG=[
 ("7.4", "hard", "a",
  "What is normalization? Explain First, Second and Third Normal Forms with the help of an example.",
  "Normalization is the step-by-step process of organizing data into related tables to reduce redundancy and remove insertion, update and deletion anomalies.\n"
  "Example (unnormalized): RESULT(RollNo, Name, ClassTeacher, TeacherPhone, Subjects-and-Marks) where one row holds several subjects and marks for a student.\n"
  "1NF: a table is in 1NF when every field holds a single atomic value and there are no repeating groups. Split the repeating subjects so each row has one subject:\n"
  "RESULT(RollNo, SubjectCode, Name, SubjectName, Marks, ClassTeacher, TeacherPhone) with primary key (RollNo, SubjectCode).\n"
  "2NF: a table is in 2NF when it is in 1NF and every non-key field depends on the whole primary key (no partial dependency). "
  "Here Name, ClassTeacher and TeacherPhone depend only on RollNo, and SubjectName only on SubjectCode. Split into:\n"
  "STUDENT(RollNo, Name, ClassTeacher, TeacherPhone); SUBJECT(SubjectCode, SubjectName); MARKS(RollNo, SubjectCode, Marks).\n"
  "3NF: a table is in 3NF when it is in 2NF and no non-key field depends on another non-key field (no transitive dependency). "
  "In STUDENT, TeacherPhone depends on ClassTeacher, not directly on RollNo. Split into:\n"
  "STUDENT(RollNo, Name, TeacherID); TEACHER(TeacherID, TeacherName, TeacherPhone).\n"
  "Result: each fact is stored once, e.g. a teacher's phone number is changed in one place only."),
 ("7.3", "medium", "a",
  "What is an Entity Relationship (E-R) model? Explain entity, attribute and relationship with the symbols used in an E-R diagram. "
  "Describe an E-R diagram for a school in which a teacher teaches many classes and each class has many students.",
  "The E-R model is a high-level conceptual data model that describes the data of an organization as entities, their attributes and the relationships among them; it is drawn as an E-R diagram before tables are designed.\n"
  "Entity: a real-world object or concept about which data is stored, e.g. STUDENT, TEACHER, CLASS; shown by a rectangle.\n"
  "Attribute: a property of an entity, e.g. RollNo, Name; shown by an ellipse joined to its entity; the key attribute is underlined; a multivalued attribute uses a double ellipse.\n"
  "Relationship: an association between entities, e.g. TEACHES, ENROLLED_IN; shown by a diamond joined to the entities by lines, with cardinality (1, M) written on the lines.\n"
  "School E-R diagram: rectangles TEACHER (TeacherID, Name, Subject), CLASS (ClassID, Section, Room) and STUDENT (RollNo, Name, Address). "
  "TEACHER is joined to CLASS through the diamond TEACHES with cardinality 1 on the teacher side and M on the class side (one teacher teaches many classes). "
  "CLASS is joined to STUDENT through the diamond HAS with 1 on the class side and M on the student side (one class has many students). "
  "Converting to tables, ClassID becomes a foreign key in STUDENT and TeacherID a foreign key in CLASS."),
 ("7.2", "medium", "a",
  "(i) What is a database and a DBMS? Describe any four advantages of using a DBMS. "
  "(ii) Explain primary key, candidate key, composite key and foreign key with examples.",
  "(i) A database is an organized collection of related data stored so that it can be easily accessed, managed and updated. "
  "A DBMS (database management system) is software used to create, maintain and query databases, e.g. MS Access, MySQL, Oracle, SQL Server.\n"
  "Advantages: reduced redundancy (data stored once); improved consistency; data sharing by many users at once; security through user accounts and permissions; "
  "integrity constraints keep data valid; backup and recovery; data independence (programs are not affected by changes in storage); easy retrieval with queries.\n"
  "(ii) Primary key: a field chosen to uniquely identify each record and cannot be empty, e.g. RollNo in STUDENT.\n"
  "Candidate key: any field or set of fields that could serve as the primary key, e.g. RollNo and CNIC in STUDENT.\n"
  "Composite key: a primary key made of two or more fields together, e.g. (RollNo, SubjectCode) in a MARKS table.\n"
  "Foreign key: a field in one table that refers to the primary key of another table to link them, e.g. ClassID in STUDENT referring to ClassID in CLASS."),
])

# ---------------------------------------------------------------- 8 Database Development
U[8] = dict(MCQ=[
 ("8.1", "easy", "In MS Access, the view used to define field names, data types and field properties is:",
  ["Design view", "Datasheet view", "Form view", "Print preview"],
  "Table structure is created and changed in Design view."),
 ("8.1", "medium", "Which field property sets a pattern for entering data, such as a phone number format?",
  ["Input mask", "Default value", "Caption", "Required"],
  "An input mask controls how data is typed into a field."),
 ("8.1", "medium", "Which MS Access data type automatically gives a unique number to each new record?",
  ["AutoNumber", "Number", "Short Text", "Yes/No"],
  "AutoNumber increases by itself for each new record and is often used as a primary key."),
 ("8.3", "easy", "Which database object is used to retrieve records that meet given criteria?",
  ["Query", "Form", "Report", "Macro"],
  "A query selects records and fields according to conditions."),
 ("8.5", "medium", "Which SQL clause is used to sort the result of a query?",
  ["ORDER BY", "GROUP BY", "WHERE", "HAVING"],
  "ORDER BY sorts rows in ascending (ASC) or descending (DESC) order."),
 ("8.2", "hard", "Enforcing referential integrity in a relationship prevents:",
  ["Adding a child record whose foreign key has no matching primary key", "Sorting the records of a table", "Creating more than one query on a table", "Using text fields in a table"],
  "Referential integrity makes sure every foreign key value matches an existing primary key value."),
], SHORT=[
 ("8.4", "easy", "Differentiate between a form and a report in MS Access.",
  "A form is an object used to enter, view and edit data one record at a time on the screen in a user-friendly layout. "
  "A report is an object used to present data in a formatted, organized way for printing, often with grouping, totals and summaries; data cannot be edited in a report."),
 ("8.1", "medium", "What is a validation rule? Give an example.",
  "A validation rule is a field property that sets a condition the entered data must satisfy; if the data breaks the rule, Access refuses it and shows the validation text message. "
  "Example: for a Marks field, the rule >=0 And <=100 stops marks outside the range 0 to 100 from being entered."),
 ("8.5", "medium", "Write an SQL statement to display the names and marks of students who obtained more than 80 marks from the table Student, with the highest marks first.",
  "```\nSELECT Name, Marks\nFROM Student\nWHERE Marks > 80\nORDER BY Marks DESC;\n```\n"
  "SELECT chooses the columns, WHERE filters the rows with marks above 80, and ORDER BY ... DESC sorts them from highest to lowest."),
 ("8.1", "easy", "What are field properties? Explain any two.",
  "Field properties are settings that control how data in a field is stored, entered and displayed. "
  "Field Size sets the maximum number of characters for a text field or the range of a number field. "
  "Default Value is the value entered automatically in a new record. Other properties are Format, Input Mask, Caption, Validation Rule and Required."),
 ("8.3", "hard", "Differentiate between a select query and an action query.",
  "A select query only retrieves and displays data from one or more tables according to criteria; it does not change the stored data. "
  "An action query changes data or tables: an update query modifies records, a delete query removes records, an append query adds records to another table, and a make-table query creates a new table from the results."),
], LONG=[
 ("8.5", "hard", "a",
  "(i) Write SQL statements to: (a) create a table Student with fields RollNo (integer, primary key), Name (text of 30 characters), Class (integer) and Marks (integer); "
  "(b) insert one record into it; (c) display all students of class 11 with marks above 60; (d) increase the marks of roll number 5 by 2; (e) delete the record of roll number 9. "
  "(ii) Differentiate between DDL and DML commands.",
  "(i)\n```\nCREATE TABLE Student (\n  RollNo INT PRIMARY KEY,\n  Name VARCHAR(30),\n  Class INT,\n  Marks INT\n);\n\n"
  "INSERT INTO Student (RollNo, Name, Class, Marks)\nVALUES (1, 'Ali Khan', 11, 78);\n\n"
  "SELECT *\nFROM Student\nWHERE Class = 11 AND Marks > 60;\n\n"
  "UPDATE Student\nSET Marks = Marks + 2\nWHERE RollNo = 5;\n\n"
  "DELETE FROM Student\nWHERE RollNo = 9;\n```\n"
  "(ii) DDL (Data Definition Language) commands define or change the structure of database objects such as tables: CREATE, ALTER, DROP, TRUNCATE. "
  "DML (Data Manipulation Language) commands work on the data stored in the tables: SELECT, INSERT, UPDATE, DELETE. "
  "DDL changes the schema, while DML changes or retrieves the records."),
])
