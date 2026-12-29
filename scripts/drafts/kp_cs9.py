# -*- coding: utf-8 -*-
"""KP (KPTBB) Computer Science 9 (National Curriculum 2006) — English only. Written by PaperBank in our own words from the KPTBB Computer Science 9.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans).
ERQs are whole 8-mark questions, so every LONG item uses part "a". Style follows the BISE Malakand SSC-I model paper."""

SECS = {
 "1.1": "Introduction, History and Generations of Computers", "1.2": "Types of Computers",
 "1.3": "Hardware Components: Input, Output and CPU", "1.4": "Memory and Storage Devices",
 "1.5": "Motherboard, Ports, Expansion Slots and Cards", "1.6": "Software and its Types",
 "2.1": "Operating System and its Functions", "2.2": "Types of Operating Systems",
 "2.3": "User Interfaces (CLI and GUI)", "2.4": "GUI Elements: Desktop, Icons, Taskbar and Windows",
 "2.5": "File Management", "2.6": "Installing Software and Utility Programs",
 "3.1": "Office Automation", "3.2": "Word Processing and the MS Word Window", "3.3": "Editing and Formatting Documents",
 "3.4": "Tables, Page Setup and Other Word Features", "3.5": "Spreadsheet Basics (MS Excel)",
 "3.6": "Formulas, Functions and Cell References", "3.7": "Charts, Sorting and Filtering", "3.8": "Presentation Software",
 "4.1": "Data Communication and its Components", "4.2": "Data Transmission Modes",
 "4.3": "Serial, Parallel, Synchronous and Asynchronous Transmission", "4.4": "Data Rate, Baud Rate and Bandwidth",
 "4.5": "Guided Transmission Media", "4.6": "Unguided Transmission Media", "4.7": "Modem and Modulation",
 "5.1": "Computer Networks and their Uses", "5.2": "Types of Networks (LAN, MAN, WAN, PAN)", "5.3": "Network Topologies",
 "5.4": "Network Devices", "5.5": "Client-Server and Peer-to-Peer Networks", "5.6": "Internet, Intranet and Extranet",
 "6.1": "Computer Security", "6.2": "Malware: Viruses, Worms, Trojans and Spyware", "6.3": "Spreading and Symptoms of Viruses",
 "6.4": "Protection Measures: Antivirus, Firewall, Passwords and Backup", "6.5": "Hacking and Cyber Crime",
 "6.6": "Computer Ethics, Copyright, Piracy and Privacy",
}

U = {}

# ---------------------------------------------------------------- 1 Fundamentals of Computer
U[1] = dict(MCQ=[
 ("1.2", "easy", "Which type of computer combines the features of both digital and analog computers?",
  ["Hybrid computer", "Mainframe computer", "Microcomputer", "Minicomputer"],
  "A hybrid computer joins analog (continuous measurement) and digital (exact calculation) technology, e.g. in hospital ICU machines."),
 ("1.3", "easy", "Which output device produces a hard copy of the result on paper?",
  ["Printer", "Monitor", "Scanner", "Speaker"],
  "A printer prints output on paper, which is called hard copy; a monitor shows soft copy."),
 ("1.1", "easy", "Which electronic component was used in first-generation computers?",
  ["Vacuum tubes", "Transistors", "Integrated circuits", "Microprocessors"],
  "First-generation computers (about 1940–1956) used vacuum tubes for circuits."),
 ("1.1", "medium", "The microprocessor was introduced in which generation of computers?",
  ["Fourth generation", "First generation", "Second generation", "Third generation"],
  "Fourth-generation computers (from 1971) use a microprocessor, which puts the whole CPU on one chip."),
 ("1.2", "medium", "The fastest and most expensive computer, used for weather forecasting and scientific research, is the:",
  ["Supercomputer", "Minicomputer", "Microcomputer", "Laptop computer"],
  "Supercomputers can perform billions of calculations per second and are used for very large problems."),
 ("1.3", "easy", "Which part of the CPU performs arithmetic and logical operations?",
  ["Arithmetic Logic Unit (ALU)", "Control Unit (CU)", "Main memory", "Hard disk"],
  "The ALU does calculations (+, −, ×, ÷) and comparisons (greater than, equal to)."),
 ("1.4", "easy", "Which memory loses its data when the computer is switched off?",
  ["RAM", "ROM", "Hard disk", "DVD"],
  "RAM is volatile memory; its contents are lost when power goes off."),
 ("1.4", "medium", "One byte is equal to:",
  ["8 bits", "4 bits", "16 bits", "1024 bits"],
  "A byte is a group of 8 bits and can store one character."),
 ("1.5", "medium", "Which port is commonly used to connect a mouse, keyboard or flash drive to a computer?",
  ["USB port", "VGA port", "RJ-45 port", "Audio jack"],
  "USB (Universal Serial Bus) ports connect most modern peripheral devices."),
 ("1.5", "medium", "A circuit board inserted into a slot on the motherboard to add a new capability to the computer is called a/an:",
  ["Expansion card", "Port", "System bus", "Heat sink"],
  "Expansion cards such as graphics, sound and network cards fit into expansion slots."),
 ("1.6", "easy", "Which of the following is system software?",
  ["Operating system", "MS Word", "MS Excel", "Media player"],
  "The operating system controls the hardware; the others are application programs."),
 ("1.1", "hard", "Who is known as the father of the computer for designing the Analytical Engine?",
  ["Charles Babbage", "Blaise Pascal", "John von Neumann", "Herman Hollerith"],
  "Charles Babbage designed the Analytical Engine, which had the main parts of a modern computer."),
], SHORT=[
 ("1.5", "medium", "Differentiate between expansion slots and expansion cards.",
  "Expansion slots are long sockets on the motherboard into which extra circuit boards can be fitted, e.g. PCI and PCI Express slots. "
  "Expansion cards are the circuit boards that are inserted into these slots to add new features or improve performance, e.g. graphics card, sound card and network interface card. "
  "The slot is part of the motherboard, while the card is a separate board. "
  "Slots provide the connection to the system bus; cards use that connection to add capability."),
 ("1.2", "easy", "Differentiate between analog and digital computers.",
  "An analog computer works on continuously changing physical quantities such as temperature, pressure, voltage or speed; a digital computer works on discrete data in the form of 0s and 1s. "
  "Analog computers give approximate results; digital computers give exact and accurate results. "
  "Analog computers have little or no memory; digital computers can store large amounts of data. "
  "Examples: speedometer and thermometer (analog); personal computer and laptop (digital)."),
 ("1.1", "medium", "Write the main features of first-generation and second-generation computers.",
  "First generation (about 1940–1956): used vacuum tubes; very large in size and consumed a lot of electricity; produced much heat and failed often; programmed in machine language; e.g. ENIAC, UNIVAC. "
  "Second generation (about 1956–1963): used transistors instead of vacuum tubes; smaller, faster, cheaper and more reliable; produced less heat; used assembly language and early high-level languages such as FORTRAN and COBOL; e.g. IBM 1401."),
 ("1.3", "easy", "What are input and output devices? Give two examples of each.",
  "Input devices are hardware used to enter data and instructions into the computer, e.g. keyboard, mouse, scanner, microphone. "
  "Output devices are hardware that show or give out the results of processing to the user, e.g. monitor, printer, speaker, projector. "
  "Input devices change user data into a form the computer understands; output devices change the computer's results into a form people understand."),
 ("1.4", "easy", "Differentiate between RAM and ROM.",
  "RAM (Random Access Memory) is volatile: its data is lost when power is off; ROM (Read Only Memory) is non-volatile and keeps its data. "
  "RAM can be read and written; ROM can normally only be read. "
  "RAM holds programs and data currently in use; ROM holds permanent start-up instructions such as the BIOS. "
  "RAM is usually larger in size (GBs) than ROM."),
 ("1.5", "easy", "What is a motherboard? Name four components found on it.",
  "The motherboard is the main printed circuit board of a computer that connects all parts so that they can communicate with each other. "
  "Components found on it: CPU socket (processor), RAM slots, ROM/BIOS chip, expansion slots (PCI/PCIe), ports (USB, HDMI, audio), chipset and the system bus. "
  "It also supplies power from the power supply to the other components."),
 ("1.6", "easy", "Differentiate between system software and application software.",
  "System software controls and manages the computer hardware and provides a platform for other programs, e.g. operating systems, utility programs and device drivers. "
  "Application software is used to perform a specific task for the user, e.g. MS Word, MS Excel, games and web browsers. "
  "The computer cannot work without system software, while application software is installed according to the user's needs. "
  "Application software runs on top of system software."),
 ("1.2", "medium", "What is a microcomputer? Name four types of microcomputers.",
  "A microcomputer is a small, low-cost computer that uses a single microprocessor as its CPU and is mostly used by one person at a time. "
  "It is used at homes, schools and offices for word processing, internet, games and study. "
  "Types: desktop computer, laptop (notebook) computer, tablet computer and smartphone (also palmtop/PDA)."),
], LONG=[
 ("1.1", "medium", "a",
  "Explain the five generations of computers. For each generation, write the main technology used and two features.",
  "1. First generation (about 1940–1956): vacuum tubes. Very large, used much electricity and produced heat; programmed in machine language; e.g. ENIAC, UNIVAC.\n"
  "2. Second generation (about 1956–1963): transistors. Smaller, faster and more reliable than the first generation; less heat; assembly and early high-level languages (FORTRAN, COBOL); e.g. IBM 1401.\n"
  "3. Third generation (about 1964–1971): integrated circuits (ICs), many transistors on one silicon chip. Smaller and cheaper; keyboards, monitors and operating systems were used; e.g. IBM System/360.\n"
  "4. Fourth generation (1971–present): microprocessors using VLSI technology, the whole CPU on one chip. Personal computers became common; GUI, networks and the internet developed; e.g. IBM PC, Apple Macintosh.\n"
  "5. Fifth generation (present and future): artificial intelligence, parallel processing and very advanced chips. Computers that can understand natural language, recognise voice and images and learn; e.g. robots, expert systems and AI assistants.\n"
  "Overall, each generation became smaller, faster, cheaper, more reliable and used less power."),
 ("1.2", "medium", "a",
  "Classify computers (i) on the basis of working into analog, digital and hybrid computers, and (ii) on the basis of size and power into super, mainframe, mini and micro computers. Give one example or use of each.",
  "(i) On the basis of working:\n"
  "Analog computer: works on continuously changing physical quantities (temperature, speed, pressure); gives approximate results; e.g. speedometer, analog thermometer.\n"
  "Digital computer: works on discrete data in binary form (0 and 1); fast and accurate; e.g. personal computer, laptop, calculator.\n"
  "Hybrid computer: combines analog and digital features; it measures with analog parts and calculates with digital parts; e.g. ICU patient-monitoring machines, petrol pump machines.\n"
  "(ii) On the basis of size and power:\n"
  "Supercomputer: largest, fastest and most expensive; used for weather forecasting, space research and nuclear research.\n"
  "Mainframe computer: large and powerful, serves hundreds or thousands of users at once; used by banks, airlines and big organizations.\n"
  "Minicomputer: medium-sized, smaller and cheaper than a mainframe; serves several users in small businesses and departments.\n"
  "Microcomputer: small, low-cost, one microprocessor, used by one person; e.g. desktop, laptop, tablet, smartphone."),
 ("1.3", "easy", "a",
  "Describe the main hardware components of a computer system: input devices, central processing unit, memory, storage devices and output devices. Give examples.",
  "Hardware is the physical parts of a computer that we can see and touch.\n"
  "1. Input devices: used to enter data and instructions, e.g. keyboard (text), mouse (pointing), scanner (pictures), microphone (sound), webcam.\n"
  "2. Central processing unit (CPU): the brain of the computer that processes data. It has the ALU, which does arithmetic and logical operations; the Control Unit, which directs and coordinates all parts; and registers, small fast storage inside the CPU.\n"
  "3. Memory (primary memory): holds data and instructions the CPU is using. RAM is temporary and volatile; ROM is permanent and stores start-up instructions; cache is very fast memory near the CPU.\n"
  "4. Storage devices (secondary storage): keep data permanently even when power is off, e.g. hard disk, SSD, USB flash drive, CD/DVD, memory card.\n"
  "5. Output devices: give results to the user, e.g. monitor (soft copy), printer (hard copy), speakers (sound), projector.\n"
  "These parts work in the cycle: input → processing → output, with storage keeping data for later use."),
 ("1.5", "medium", "a",
  "What is a port? Explain six common ports of a computer and their uses. Also explain expansion slots and expansion cards with examples.",
  "A port is a connection point (socket) on the computer through which external devices are connected to the motherboard.\n"
  "1. USB port: connects keyboard, mouse, flash drive, printer, phone; fast and supports plug-and-play.\n"
  "2. HDMI port: carries high-definition video and audio to an LCD, TV or projector.\n"
  "3. VGA port: older port that sends analog video signals to a monitor or projector.\n"
  "4. Ethernet (RJ-45) port: connects the computer to a wired network or internet router.\n"
  "5. Audio ports (jacks): connect speakers, headphones and microphones.\n"
  "6. PS/2, serial and parallel ports: older ports; PS/2 for keyboard and mouse, serial (one bit at a time) for modems, parallel (several bits at a time) for old printers.\n"
  "Expansion slots: sockets on the motherboard (e.g. PCI, PCI Express) used to add circuit boards.\n"
  "Expansion cards: boards fitted in the slots to add or improve features, e.g. graphics card (better video), sound card (better sound), network interface card (network connection), TV tuner card."),
 ("1.6", "easy", "a",
  "What is software? Explain system software and application software with their types and examples.",
  "Software is a set of programs (instructions) that tells the computer what to do. It cannot be touched.\n"
  "A. System software: controls and manages hardware and provides a base for other programs.\n"
  "1. Operating system: manages all hardware and software, e.g. Windows, Linux, macOS, Android.\n"
  "2. Utility programs: maintain and protect the computer, e.g. antivirus, disk cleanup, backup, file compression.\n"
  "3. Device drivers: allow the OS to use a particular device such as a printer or graphics card.\n"
  "4. Language translators: convert programs into machine code (assembler, compiler, interpreter).\n"
  "B. Application software: programs that help users do specific tasks.\n"
  "1. General-purpose (packaged) software: used for common tasks by many people, e.g. MS Word, MS Excel, PowerPoint, web browsers.\n"
  "2. Special-purpose/custom software: made for one particular task or organization, e.g. school result system, bank software, hospital management, payroll.\n"
  "System software is necessary to run the computer, while application software is chosen according to the user's needs."),
])

# ---------------------------------------------------------------- 2 Fundamentals of Operating System
U[2] = dict(MCQ=[
 ("2.4", "easy", "In Windows, deleted files and folders are temporarily kept in the:",
  ["Recycle Bin", "Documents folder", "Taskbar", "Control Panel"],
  "Deleted items go to the Recycle Bin, from where they can be restored."),
 ("2.1", "easy", "Which of the following is NOT an operating system?",
  ["MS Word", "Windows", "Linux", "macOS"],
  "MS Word is word-processing application software."),
 ("2.2", "medium", "An operating system that responds to input immediately and is used in air traffic control and robots is a:",
  ["Real-time operating system", "Batch processing operating system", "Time-sharing operating system", "Single-user operating system"],
  "A real-time OS must give a response within a fixed, very short time."),
 ("2.2", "medium", "In which type of operating system are similar jobs grouped together and processed one after another without user interaction?",
  ["Batch processing operating system", "Real-time operating system", "Multi-user operating system", "Mobile operating system"],
  "A batch OS collects jobs into batches and runs them without the user taking part."),
 ("2.3", "easy", "In which type of user interface does the user type commands with the keyboard?",
  ["Command line interface (CLI)", "Graphical user interface (GUI)", "Touch interface", "Voice interface"],
  "In a CLI the user types text commands at a prompt."),
 ("2.3", "easy", "MS-DOS is an example of an operating system with a:",
  ["Command line interface", "Graphical user interface", "Real-time interface", "Touch screen interface"],
  "MS-DOS uses typed commands such as DIR, COPY and DEL."),
 ("2.4", "easy", "The bar at the bottom of the Windows screen that shows the Start button and running programs is the:",
  ["Taskbar", "Title bar", "Status bar", "Scroll bar"],
  "The taskbar shows the Start button, pinned and open programs, and the clock."),
 ("2.5", "medium", "Which key combination deletes a selected file permanently without sending it to the Recycle Bin?",
  ["Shift + Delete", "Ctrl + Delete", "Alt + F4", "Ctrl + Z"],
  "Shift + Delete removes the file permanently after confirmation."),
 ("2.5", "easy", "A container used to organize and store related files is called a:",
  ["Folder", "Icon", "Taskbar", "Window"],
  "Folders (directories) hold files and other folders."),
 ("2.2", "hard", "An operating system that can use two or more processors in one computer at the same time is called a:",
  ["Multiprocessing operating system", "Batch processing operating system", "Single-tasking operating system", "Command line operating system"],
  "A multiprocessing OS divides work among several CPUs to increase speed."),
 ("2.6", "medium", "Which utility program removes unnecessary and temporary files to free space on the disk?",
  ["Disk Cleanup", "Device driver", "Compiler", "Word processor"],
  "Disk Cleanup deletes temporary files, emptied Recycle Bin items and other unneeded files."),
 ("2.1", "medium", "The process of loading the operating system into main memory when the computer is switched on is called:",
  ["Booting", "Formatting", "Compiling", "Scanning"],
  "During booting, the BIOS checks the hardware and then loads the OS into RAM."),
], SHORT=[
 ("2.2", "easy", "Differentiate between a single-user and a multi-user operating system.",
  "A single-user operating system allows only one user to use the computer at a time, e.g. MS-DOS, Windows 10 on a home PC, Android on a phone. "
  "A multi-user operating system allows many users to use the computer's resources at the same time, usually through terminals or a network, e.g. UNIX, Linux servers, Windows Server. "
  "Single-user systems are simple and cheap; multi-user systems are more complex and must share CPU time, memory and devices fairly and keep each user's data secure."),
 ("2.3", "easy", "Differentiate between CLI and GUI.",
  "CLI (Command Line Interface): the user types commands with the keyboard; commands must be remembered and typed exactly; uses less memory and is fast for experts; e.g. MS-DOS, Linux terminal. "
  "GUI (Graphical User Interface): the user works with icons, windows, menus and buttons using a mouse or touch; easy to learn for beginners; needs more memory and processing power; e.g. Windows, macOS."),
 ("2.1", "easy", "Write four functions of an operating system.",
  "1. Process (processor) management: decides which program uses the CPU and for how long. "
  "2. Memory management: allocates and frees main memory for programs. "
  "3. File management: creates, stores, names, copies, moves and deletes files and folders. "
  "4. Device management: controls input/output devices using device drivers. "
  "Other functions: providing a user interface, security through passwords and handling errors."),
 ("2.2", "medium", "What is a time-sharing operating system? How does it work?",
  "A time-sharing operating system allows many users to use one computer at the same time. "
  "The CPU time is divided into very small parts called time slices. "
  "Each user's program gets the CPU for one time slice in turn, then the CPU moves to the next user. "
  "Switching is so fast that every user feels the computer is working only for them; e.g. UNIX on a server used through terminals."),
 ("2.4", "easy", "What is the Recycle Bin? How can a deleted file be restored from it?",
  "The Recycle Bin is a special folder on the Windows desktop that temporarily stores files and folders deleted from the hard disk. "
  "Deleted items stay there until the Recycle Bin is emptied, so they can be recovered. "
  "To restore: open the Recycle Bin, select (right-click) the file and choose Restore; the file goes back to its original location. "
  "Emptying the Recycle Bin removes the files permanently."),
 ("2.5", "medium", "What is a file extension? Give four examples with the type of file.",
  "A file extension is the group of letters after the dot in a file name that shows the type of file and the program that opens it, e.g. report.docx. "
  "Examples: .docx – Word document; .xlsx – Excel workbook; .pptx – PowerPoint presentation; .txt – plain text file; .jpg – picture; .mp3 – audio; .exe – executable program."),
 ("2.6", "medium", "What are utility programs? Give four examples.",
  "Utility programs are system software that help to maintain, protect and improve the performance of the computer. "
  "Examples: antivirus (finds and removes viruses); Disk Cleanup (deletes unnecessary files); disk defragmenter (rearranges file pieces for faster access); "
  "backup software (makes copies of data); file compression tools such as WinZip or WinRAR (reduce file size)."),
 ("2.1", "medium", "Differentiate between cold booting and warm booting.",
  "Cold booting means starting the computer when it is completely off, by pressing the power button; the BIOS runs the full power-on self-test (POST) and loads the OS. "
  "Warm booting means restarting a computer that is already on, using the Restart option or Ctrl + Alt + Delete, without switching the power off. "
  "Warm booting is used when the computer hangs or after installing software. "
  "Cold booting takes longer because all hardware checks are done from the start."),
], LONG=[
 ("2.4", "easy", "a",
  "Explain four basic icons found on the desktop of a GUI operating system such as Windows.",
  "An icon is a small picture on the desktop that represents a program, file, folder or device; double-clicking it opens the item.\n"
  "1. This PC (My Computer): shows all drives of the computer such as Local Disk (C:), DVD drive and USB drives. It is used to open drives, browse files and folders and see the storage space and properties of the computer.\n"
  "2. Recycle Bin: stores deleted files and folders temporarily. Items can be restored to their original place, or the bin can be emptied to delete them permanently and free disk space.\n"
  "3. Documents (My Documents): the default folder for saving the user's personal files such as Word documents, spreadsheets and pictures, so they are easy to find.\n"
  "4. Network (My Network Places): shows other computers, printers and shared folders connected to the network, so the user can share files and devices.\n"
  "Other icons may include Control Panel, Internet browser and shortcuts to programs, which have a small arrow on them."),
 ("2.1", "medium", "a",
  "What is an operating system? Explain its main functions in detail.",
  "An operating system (OS) is the main system software that manages the computer's hardware and software and acts as an interface between the user and the computer, e.g. Windows, Linux, macOS, Android.\n"
  "1. Process management: decides which program runs on the CPU, for how long and in what order, so several programs can run smoothly.\n"
  "2. Memory management: allocates main memory to programs when they start and frees it when they end; keeps programs from using each other's memory.\n"
  "3. File management: organizes data into files and folders; creates, names, copies, moves, deletes files and keeps track of where they are stored on disk.\n"
  "4. Device (I/O) management: controls input and output devices like keyboard, printer and disk using device drivers.\n"
  "5. User interface: provides a CLI or GUI through which the user gives commands.\n"
  "6. Security: protects data with user accounts and passwords and stops unauthorized access.\n"
  "7. Booting and error handling: loads itself at start-up and detects and reports errors."),
 ("2.2", "medium", "a",
  "Explain the following types of operating systems with examples: (i) batch processing, (ii) time-sharing, (iii) real-time, (iv) multiprocessing.",
  "(i) Batch processing OS: jobs of a similar type are collected into groups (batches) and processed one after another without user interaction. It is suitable for large repetitive jobs such as payroll, bills and bank statements. Disadvantage: the user cannot interact and must wait for results.\n"
  "(ii) Time-sharing OS: lets many users share one computer at the same time. CPU time is divided into small time slices and each user gets the CPU in turn so quickly that everyone gets a quick response, e.g. UNIX on a central server.\n"
  "(iii) Real-time OS: processes data and responds immediately, within a fixed time limit. Used where delay is dangerous, e.g. air traffic control, missile systems, medical machines, industrial robots, car airbag systems.\n"
  "(iv) Multiprocessing OS: uses two or more CPUs (or cores) in one computer that work together. Tasks are shared among processors, so work is done faster and the system keeps working if one processor fails, e.g. Windows, Linux on multi-core computers."),
 ("2.3", "medium", "a",
  "Compare the command line interface (CLI) and the graphical user interface (GUI). Give two advantages and two disadvantages of each.",
  "CLI: the user interacts by typing commands at a prompt, e.g. MS-DOS (C:\\> DIR) and the Linux terminal.\n"
  "Advantages of CLI: needs less memory and processing power; fast for experienced users who know the commands.\n"
  "Disadvantages of CLI: commands are hard to remember and must be typed exactly; difficult for beginners, a small spelling mistake causes an error.\n"
  "GUI: the user interacts with pictures such as icons, windows, menus and buttons using a mouse, keyboard or touch, e.g. Windows, macOS, Android.\n"
  "Advantages of GUI: easy to learn and use; several programs can be seen and used in different windows; no need to remember commands.\n"
  "Disadvantages of GUI: needs more RAM, storage and a faster processor; some tasks take more steps than one typed command.\n"
  "Conclusion: CLI is preferred by experts and on servers, while GUI is preferred by most ordinary users."),
 ("2.4", "medium", "a",
  "Describe the following GUI elements of Windows: (i) desktop, (ii) taskbar, (iii) Start menu, (iv) parts of a window.",
  "(i) Desktop: the main screen that appears after Windows starts. It shows icons, shortcuts and a background picture (wallpaper), and is the user's working area.\n"
  "(ii) Taskbar: the bar usually at the bottom of the screen. It contains the Start button, search box, buttons of pinned and open programs, and the notification area with clock, volume and network icons. It is used to switch between open programs.\n"
  "(iii) Start menu: opens when the Start button is clicked. It gives access to all installed programs, settings, recently used files, and the power options (Shut down, Restart, Sleep).\n"
  "(iv) Parts of a window: title bar (shows the program/file name), Minimize, Maximize/Restore and Close buttons, menu bar or ribbon (commands), toolbar, address bar (in File Explorer), work area, scroll bars (to see hidden parts) and status bar (information at the bottom)."),
 ("2.5", "medium", "a",
  "What is file management? Write the steps to (i) create a new folder, (ii) rename a file, (iii) copy a file, (iv) move a file and (v) delete a file in Windows.",
  "File management means organizing files and folders on storage so that they can be found, used and protected easily. It includes creating, naming, copying, moving and deleting.\n"
  "(i) Create a folder: open the drive or folder in File Explorer, right-click an empty area, choose New → Folder, type a name and press Enter.\n"
  "(ii) Rename a file: right-click the file, choose Rename (or press F2), type the new name and press Enter.\n"
  "(iii) Copy a file: select the file, press Ctrl + C (or right-click → Copy), open the destination folder and press Ctrl + V (Paste). The original stays in place.\n"
  "(iv) Move a file: select the file, press Ctrl + X (Cut), open the destination folder and press Ctrl + V. The file is removed from the old place. It can also be dragged to the new folder.\n"
  "(v) Delete a file: select it and press Delete (or right-click → Delete); it goes to the Recycle Bin. Shift + Delete removes it permanently.\n"
  "Good practice: use meaningful names and keep related files in separate folders."),
 ("2.6", "hard", "a",
  "Write the steps for installing application software on a computer and for installing an operating system. Also explain how a program is uninstalled.",
  "Installing application software:\n"
  "1. Check the system requirements (OS version, RAM, disk space).\n"
  "2. Get the setup file from a CD/DVD, USB or the official website/app store.\n"
  "3. Double-click the setup file (e.g. setup.exe) and allow it to run.\n"
  "4. Read and accept the licence agreement, choose the installation folder and options, then click Install.\n"
  "5. Wait for files to be copied, click Finish, and restart the computer if asked.\n"
  "Installing an operating system:\n"
  "1. Back up important data. 2. Insert the bootable DVD/USB of the OS and set it as the first boot device in BIOS settings. "
  "3. Restart the computer and boot from the DVD/USB. 4. Choose language, enter the product key and accept the licence. "
  "5. Select or create a partition on the hard disk (and format it). 6. Wait while files are copied, then set user name, password, time zone and network.\n"
  "Uninstalling: open Control Panel → Programs and Features (or Settings → Apps), select the program and click Uninstall, then follow the steps. This removes its files and frees disk space."),
])

# ---------------------------------------------------------------- 3 Office Automation
U[3] = dict(MCQ=[
 ("3.5", "easy", "The basic unit for entering data in MS Excel is a:",
  ["Cell", "Row", "Column", "Worksheet"],
  "A cell is the box where a row and a column meet; data is typed into cells."),
 ("3.5", "easy", "In MS Excel, rows are denoted by:",
  ["Numbers", "Letters", "Symbols", "Roman numerals"],
  "Rows are numbered 1, 2, 3, … and columns are lettered A, B, C, …"),
 ("3.5", "easy", "An MS Excel file that contains one or more worksheets is called a:",
  ["Workbook", "Document", "Presentation", "Database"],
  "An Excel file is a workbook made up of worksheets."),
 ("3.3", "easy", "To move text from one place to another in a document, we use:",
  ["Cut and Paste", "Copy and Paste", "Undo and Redo", "Find and Replace"],
  "Cut removes the text from its place and Paste puts it at the new place."),
 ("3.2", "easy", "Which of the following is word processing software?",
  ["MS Word", "MS Excel", "MS PowerPoint", "MS Access"],
  "MS Word is used to create and edit text documents."),
 ("3.1", "easy", "The use of computers and software to create, store and share office information electronically is called:",
  ["Office automation", "Data communication", "Networking", "Programming"],
  "Office automation uses word processors, spreadsheets, e-mail and similar tools for office work."),
 ("3.6", "medium", "In MS Excel, every formula must begin with:",
  ["Equal sign (=)", "Colon (:)", "Hash sign (#)", "Dollar sign ($)"],
  "Typing = first tells Excel that the entry is a formula, e.g. =A1+B1."),
 ("3.6", "medium", "Which MS Excel function adds all the numbers in a range of cells?",
  ["SUM", "COUNT", "MAX", "AVERAGE"],
  "=SUM(A1:A10) adds the values from A1 to A10."),
 ("3.6", "medium", "What is the result of the Excel formula =AVERAGE(4, 6, 8)?",
  ["6", "18", "8", "3"],
  "Average = (4 + 6 + 8) ÷ 3 = 18 ÷ 3 = 6."),
 ("3.6", "hard", "Which of the following is an absolute cell reference in MS Excel?",
  ["$A$1", "A1", "A$1", "$A1"],
  "Dollar signs before both the column letter and row number fix the reference; A$1 and $A1 are mixed references."),
 ("3.4", "medium", "Text such as a title or date that appears at the top of every page of a Word document is called a:",
  ["Header", "Footer", "Footnote", "Margin"],
  "A header appears in the top margin of every page; a footer appears at the bottom."),
 ("3.4", "medium", "Which MS Word feature is used to create personalized letters for many people from one main document and a list of names?",
  ["Mail Merge", "Find and Replace", "Track Changes", "Word Count"],
  "Mail Merge combines a main document with a data source to produce many letters or envelopes."),
 ("3.3", "medium", "Which key is pressed in MS Word to check spelling and grammar?",
  ["F7", "F5", "F1", "F12"],
  "F7 opens the Spelling and Grammar check."),
 ("3.7", "medium", "Which Excel feature temporarily hides rows that do not meet a given condition?",
  ["Filter", "Sort", "Merge", "Freeze Panes"],
  "Filter shows only the rows that match the selected criteria; Sort only changes the order."),
 ("3.8", "easy", "Each page of a PowerPoint presentation is called a:",
  ["Slide", "Sheet", "Cell", "Frame"],
  "A presentation is made up of slides shown one after another."),
], SHORT=[
 ("3.4", "medium", "Write four uses of hyperlinks in a Word document.",
  "A hyperlink is clickable text or a picture that takes the reader to another location. Uses: "
  "1. To open a web page on the internet from the document. "
  "2. To jump to another place (heading or bookmark) in the same document, e.g. from a table of contents. "
  "3. To open another file such as a different Word document, spreadsheet or picture. "
  "4. To create a new e-mail message addressed to a given e-mail address. "
  "A hyperlink is inserted with Insert → Link or Ctrl + K."),
 ("3.2", "easy", "Give four examples of word processing software.",
  "1. Microsoft Word. 2. Google Docs (online). 3. LibreOffice Writer (free and open source). 4. WordPad (comes with Windows). "
  "Other examples: Apple Pages, WPS Writer, Corel WordPerfect. "
  "All of these are used to type, edit, format, save and print documents."),
 ("3.2", "easy", "Define the Title Bar and the Status Bar of MS Word.",
  "Title Bar: the bar at the very top of the MS Word window. It shows the name of the open document and the program name (e.g. Document1 – Word), and contains the Minimize, Maximize/Restore and Close buttons; the Quick Access Toolbar is often shown on it. "
  "Status Bar: the bar at the bottom of the window. It shows information about the document, such as the current page number and total pages, word count, language and proofing status, and it has the view buttons and the zoom slider."),
 ("3.3", "easy", "Differentiate between Copy-Paste and Cut-Paste.",
  "Copy-Paste makes a duplicate of the selected text or object and places it at a new location; the original remains in its place. Shortcut: Ctrl + C then Ctrl + V. "
  "Cut-Paste removes the selected text or object from its original location and places it at the new location, i.e. it moves the item. Shortcut: Ctrl + X then Ctrl + V. "
  "Copy is used to repeat content; Cut is used to move content."),
 ("3.4", "medium", "What is Mail Merge? Name its main parts.",
  "Mail Merge is an MS Word feature used to create many personalized letters, envelopes or labels at once, e.g. the same invitation sent to 100 people with their own names and addresses. "
  "Main parts: 1. Main document – the common text of the letter with merge fields. "
  "2. Data source – the list of names, addresses and other details (Excel sheet, Access table or Word table). "
  "3. Merge fields – placeholders such as «Name» and «Address». 4. Merged document – the final letters produced for every record."),
 ("3.5", "easy", "Differentiate between a workbook and a worksheet in MS Excel.",
  "A workbook is a complete Excel file (saved with the .xlsx extension) that can contain one or more worksheets. "
  "A worksheet is a single page (sheet) inside a workbook, made up of rows and columns of cells, shown by tabs such as Sheet1, Sheet2 at the bottom. "
  "A workbook is like a book or register, and worksheets are like its pages. "
  "Worksheets can be added, deleted, renamed and moved within a workbook."),
 ("3.6", "medium", "What is a cell reference? Differentiate between relative and absolute cell references.",
  "A cell reference is the address of a cell, made of its column letter and row number, e.g. B3 means column B, row 3. "
  "A relative reference (e.g. A1) changes automatically when a formula is copied to another cell; =A1+B1 copied one row down becomes =A2+B2. "
  "An absolute reference (e.g. $A$1) does not change when the formula is copied, because the dollar signs fix the column and row. "
  "Absolute references are used for a fixed value such as a tax rate kept in one cell."),
 ("3.6", "medium", "Differentiate between a formula and a function in MS Excel with one example of each.",
  "A formula is an expression written by the user to perform a calculation; it starts with = and uses cell references, values and operators, e.g. =A1+A2*B1. "
  "A function is a built-in, ready-made formula in Excel with a name and arguments in brackets, e.g. =SUM(A1:A10) or =MAX(B2:B8). "
  "Functions save time for long or complex calculations; a formula may contain functions inside it, e.g. =SUM(A1:A5)/5."),
 ("3.8", "easy", "What is presentation software? Write four of its features.",
  "Presentation software is used to make slide shows that present information with text, pictures, charts and sound, e.g. MS PowerPoint, Google Slides. "
  "Features: 1. Ready-made slide layouts, themes and designs. 2. Inserting pictures, charts, tables, audio and video. "
  "3. Animations (effects on objects) and transitions (effects between slides). 4. Slide Show view to present full screen, started with F5; speaker notes and printing handouts are also available."),
 ("3.1", "easy", "What is office automation? Write four of its advantages.",
  "Office automation is the use of computers, software (word processors, spreadsheets, presentations, e-mail) and devices (printers, scanners) to create, store, process and share office information electronically. "
  "Advantages: 1. Work is done faster and more accurately. 2. Less paper is used and files take less space. "
  "3. Information can be searched, edited and shared easily, e.g. by e-mail. 4. Saves time and cost and improves communication between offices."),
], LONG=[
 ("3.2", "easy", "a",
  "Explain the main components of the MS Word window.",
  "1. Title Bar: at the top; shows the document and program name and has Minimize, Maximize/Restore and Close buttons.\n"
  "2. Quick Access Toolbar: small toolbar (usually at the top left) with frequently used commands such as Save, Undo and Redo; it can be customized.\n"
  "3. File tab (Backstage view): gives commands for New, Open, Save, Save As, Print, Share and Options.\n"
  "4. Ribbon: the wide strip of commands below the title bar, organized into tabs (Home, Insert, Design, Layout, References, Mailings, Review, View); each tab has groups such as Font and Paragraph.\n"
  "5. Ruler: horizontal and vertical rulers used to set margins, indents and tab stops.\n"
  "6. Document area (work area): the white area where text is typed and edited; the blinking insertion point shows where text will appear.\n"
  "7. Scroll bars: vertical and horizontal bars used to move through the document.\n"
  "8. Status Bar: at the bottom; shows page number, word count, language, view buttons (Read Mode, Print Layout, Web Layout) and the zoom slider."),
 ("3.3", "medium", "a",
  "Explain text formatting and paragraph formatting in MS Word with examples of the options available.",
  "Formatting means changing the appearance of a document to make it attractive and easy to read.\n"
  "Text (character) formatting – Home tab → Font group:\n"
  "1. Font face: changes the style of letters, e.g. Times New Roman, Arial, Calibri.\n"
  "2. Font size: makes text bigger or smaller, e.g. 12 or 16 points.\n"
  "3. Font styles: Bold (Ctrl + B), Italic (Ctrl + I), Underline (Ctrl + U).\n"
  "4. Font colour, highlight colour, strikethrough, subscript (H₂O) and superscript (x²); Change Case (UPPERCASE, lowercase).\n"
  "Paragraph formatting – Home tab → Paragraph group:\n"
  "1. Alignment: Left (Ctrl + L), Center (Ctrl + E), Right (Ctrl + R) and Justify (Ctrl + J).\n"
  "2. Line spacing and spacing before/after paragraphs, e.g. 1.0, 1.5, 2.0.\n"
  "3. Indentation: moves a paragraph away from the margin (left, right, first-line, hanging indents).\n"
  "4. Bullets and numbering for lists; borders and shading around paragraphs.\n"
  "Format Painter can copy formatting from one part of the text to another."),
 ("3.4", "medium", "a",
  "Write how each of the following is done in MS Word: (i) inserting a table and adding rows or columns, (ii) page setup, (iii) inserting a header and footer, (iv) finding and replacing a word.",
  "(i) Table: Insert tab → Table → drag over the grid or choose Insert Table and enter the number of columns and rows. To add rows or columns, right-click a cell → Insert → Insert Rows Above/Below or Columns Left/Right (or use the Table Layout tab). Cells can be merged or split and borders and shading applied.\n"
  "(ii) Page setup: Layout tab → Page Setup group. Margins sets the blank space around the page; Orientation chooses Portrait (tall) or Landscape (wide); Size chooses paper size such as A4, Letter or Legal; Columns divides text into columns.\n"
  "(iii) Header and footer: Insert tab → Header (or Footer) → choose a design and type the text, such as a title, school name or date; page numbers are added with Insert → Page Number. The text then appears on every page. Double-click the main text or click Close Header and Footer to return.\n"
  "(iv) Find and replace: Home tab → Find (Ctrl + F) shows every place a word appears. Replace (Ctrl + H) opens a box: type the word in Find what, type the new word in Replace with, then click Replace (one at a time) or Replace All (every occurrence)."),
 ("3.6", "medium", "a",
  "Explain the MS Excel functions SUM, AVERAGE, MAX, MIN and COUNT with an example of each. If cells A1 to A5 contain 10, 20, 30, 40 and 50, write the result of each function for the range A1:A5.",
  "A function is a ready-made formula. It starts with =, followed by the function name and the range in brackets.\n"
  "1. SUM: adds all numbers in the range. =SUM(A1:A5) = 10+20+30+40+50 = 150.\n"
  "2. AVERAGE: finds the arithmetic mean (sum ÷ number of values). =AVERAGE(A1:A5) = 150 ÷ 5 = 30.\n"
  "3. MAX: returns the largest value. =MAX(A1:A5) = 50.\n"
  "4. MIN: returns the smallest value. =MIN(A1:A5) = 10.\n"
  "5. COUNT: counts how many cells contain numbers. =COUNT(A1:A5) = 5.\n"
  "Steps to use a function: click the cell where the result is needed, type the function (e.g. =SUM(A1:A5)) and press Enter, or use the AutoSum button / Insert Function (fx).\n"
  "If a value in the range is changed, Excel recalculates the result automatically."),
 ("3.7", "hard", "a",
  "What is a chart in MS Excel? Write the steps to create a chart and describe four types of charts. Also explain sorting and filtering of data.",
  "A chart is a graphical (pictorial) representation of worksheet data that makes comparisons and trends easy to understand.\n"
  "Steps: 1. Select the data, including headings. 2. Go to Insert tab → Charts group. 3. Choose the chart type (or Recommended Charts). 4. The chart appears on the sheet; add a chart title, axis titles, labels and legend using the Chart Design/Format tabs.\n"
  "Types: Column/Bar chart – compares values with vertical or horizontal bars, e.g. marks of students. Line chart – shows changes over time, e.g. monthly temperature. "
  "Pie chart – shows parts of a whole as slices, e.g. share of expenses. Area or scatter chart – shows totals over time or the relation between two sets of values.\n"
  "Sorting: arranges rows in order of a column, ascending (A to Z, smallest to largest) or descending (Z to A, largest to smallest). Data tab → Sort.\n"
  "Filtering: shows only the rows that meet a condition and hides the others temporarily, e.g. only students with marks above 80. Data tab → Filter, then use the drop-down arrows in the headings. Clearing the filter shows all rows again."),
])

# ---------------------------------------------------------------- 4 Data Communication
U[4] = dict(MCQ=[
 ("4.3", "easy", "In which type of transmission are all eight bits of a byte sent at the same time over eight separate wires?",
  ["Parallel transmission", "Serial transmission", "Asynchronous transmission", "Simplex transmission"],
  "Parallel transmission sends several bits together, one on each wire."),
 ("4.6", "easy", "Which of the following is an unguided (wireless) transmission medium?",
  ["Microwave", "Twisted pair cable", "Coaxial cable", "Fibre optic cable"],
  "Microwave, radio, satellite and infrared send signals through air or space without cables."),
 ("4.2", "easy", "The transmission mode in which data flows in only one direction is called:",
  ["Simplex", "Half duplex", "Full duplex", "Multiplex"],
  "In simplex mode only the sender sends and only the receiver receives, e.g. radio and TV broadcast."),
 ("4.2", "medium", "Communication through a walkie-talkie is an example of which transmission mode?",
  ["Half duplex", "Simplex", "Full duplex", "Parallel"],
  "Both sides can talk, but only one at a time."),
 ("4.2", "medium", "A telephone conversation in which both people can talk and listen at the same time uses:",
  ["Full duplex mode", "Half duplex mode", "Simplex mode", "Serial mode"],
  "Full duplex allows data to flow in both directions at the same time."),
 ("4.1", "easy", "A set of rules that governs data communication between devices is called a:",
  ["Protocol", "Medium", "Message", "Modem"],
  "Protocols such as TCP/IP and HTTP set the rules for how data is sent and received."),
 ("4.5", "easy", "Which transmission medium carries data in the form of light pulses?",
  ["Fibre optic cable", "Coaxial cable", "Twisted pair cable", "Radio waves"],
  "Fibre optic cable uses light travelling through thin glass or plastic fibres."),
 ("4.4", "medium", "Baud rate is the number of:",
  ["Signal units (signal changes) sent per second", "Bits sent per second", "Bytes stored per second", "Characters printed per minute"],
  "Baud rate counts signal elements per second; bit rate counts bits per second."),
 ("4.7", "easy", "Which device converts digital signals into analog signals and analog signals back into digital signals?",
  ["Modem", "Router", "Hub", "Repeater"],
  "Modem stands for modulator–demodulator."),
 ("4.3", "medium", "In which type of transmission is each character sent with a start bit and a stop bit?",
  ["Asynchronous transmission", "Synchronous transmission", "Parallel transmission", "Full duplex transmission"],
  "Asynchronous transmission marks each character with start and stop bits, so no common clock is needed."),
 ("4.6", "hard", "Communication satellites in geostationary orbit are placed at a height of about:",
  ["36,000 km", "3,600 km", "360 km", "360,000 km"],
  "At about 36,000 km above the equator a satellite moves with the Earth's rotation and appears fixed in the sky."),
 ("4.5", "medium", "Which cable, used for cable TV, has a central copper conductor surrounded by insulation, a braided metal shield and an outer jacket?",
  ["Coaxial cable", "Twisted pair cable", "Fibre optic cable", "USB cable"],
  "This layered structure is the coaxial cable; the shield reduces interference."),
], SHORT=[
 ("4.4", "medium", "Differentiate between data rate and baud rate. Write the formula relating them.",
  "Data rate (bit rate) is the number of bits transmitted per second; it is measured in bits per second (bps), e.g. kbps or Mbps. "
  "Baud rate is the number of signal units (signal changes) transmitted per second; it is measured in baud. "
  "One signal unit may carry one or more bits, so: Data rate = Baud rate × Number of bits per signal unit. "
  "Example: if baud rate = 1000 and each signal unit carries 4 bits, data rate = 1000 × 4 = 4000 bps. Data rate is always equal to or greater than baud rate."),
 ("4.1", "easy", "What are sending and receiving devices? Give two examples of each.",
  "A sending device (sender/transmitter) is the device that creates and sends the message, e.g. a computer sending an e-mail, a mobile phone, a TV station transmitter, a microphone. "
  "A receiving device (receiver) is the device that accepts the message at the other end, e.g. a computer receiving the e-mail, a mobile phone, a television set, a printer. "
  "The same device, such as a computer or phone, can act as sender at one time and receiver at another."),
 ("4.1", "easy", "Name and define the five components of data communication.",
  "1. Message: the data or information to be communicated (text, numbers, pictures, sound, video). "
  "2. Sender: the device that sends the message, e.g. a computer or phone. "
  "3. Receiver: the device that receives the message. "
  "4. Transmission medium: the physical path through which the message travels, e.g. cable or radio waves. "
  "5. Protocol: the set of rules both sender and receiver follow for communication."),
 ("4.3", "easy", "Differentiate between serial and parallel transmission.",
  "In serial transmission data is sent one bit at a time over a single wire/channel; in parallel transmission several bits (e.g. 8) are sent at the same time over separate wires. "
  "Serial transmission is slower but cheaper and reliable over long distances; parallel transmission is faster but expensive and suitable only for short distances. "
  "Examples: USB and network cables use serial transmission; the old printer cable and internal buses use parallel transmission."),
 ("4.3", "medium", "Differentiate between synchronous and asynchronous transmission.",
  "Asynchronous transmission sends data one character at a time; each character has a start bit and a stop bit, and the gap between characters can vary, e.g. typing on a keyboard. "
  "Synchronous transmission sends data as continuous blocks (frames) of characters without start and stop bits for each character; sender and receiver use a common clock signal. "
  "Asynchronous is simple and cheap but slower; synchronous is faster and more efficient and is used for large data transfers between computers."),
 ("4.4", "medium", "What is bandwidth? How is it measured?",
  "Bandwidth is the capacity of a communication channel, i.e. the amount of data it can carry in a given time. "
  "For analog signals, bandwidth is the range of frequencies a channel can carry (difference between highest and lowest frequency), measured in hertz (Hz). "
  "For digital communication, bandwidth is expressed as bits per second (bps, kbps, Mbps, Gbps). "
  "Higher bandwidth means more data can be sent faster, e.g. fibre optic has very high bandwidth."),
 ("4.5", "easy", "Differentiate between guided and unguided transmission media.",
  "Guided (wired) media carry signals through a physical cable from sender to receiver, e.g. twisted pair, coaxial and fibre optic cables. "
  "Unguided (wireless) media carry signals through air, water or space as electromagnetic waves without any cable, e.g. radio waves, microwaves, satellite and infrared. "
  "Guided media are more secure and have less interference but are limited by cable length; unguided media allow mobility and long-distance communication but are affected by weather and obstacles."),
 ("4.7", "easy", "What is a modem? Explain modulation and demodulation.",
  "A modem (modulator–demodulator) is a device that lets a computer send and receive digital data over analog lines such as telephone lines. "
  "Modulation: at the sending end, the modem changes digital signals (0s and 1s) of the computer into analog signals that can travel on the telephone line. "
  "Demodulation: at the receiving end, the modem changes the analog signals back into digital signals for the computer. "
  "Modems are used to connect to the internet, e.g. DSL modems."),
], LONG=[
 ("4.2", "easy", "a",
  "What is a data transmission mode? Explain simplex, half duplex and full duplex modes in detail with examples.",
  "Data transmission mode means the direction in which data flows between two connected devices.\n"
  "1. Simplex mode: data flows in only one direction. One device can only send and the other can only receive; the receiver cannot reply. "
  "Examples: radio and TV broadcasting, keyboard to computer, computer to printer, loudspeaker announcement. Advantage: the full channel capacity is used in one direction. Disadvantage: no feedback is possible.\n"
  "2. Half duplex mode: data can flow in both directions, but only one direction at a time. When one device sends, the other must wait and receive, then they can switch. "
  "Examples: walkie-talkie (press to talk), police wireless sets. Advantage: two-way communication on one channel. Disadvantage: slower because the devices must take turns.\n"
  "3. Full duplex mode: data flows in both directions at the same time. Both devices can send and receive simultaneously. "
  "Examples: telephone and mobile phone calls, video calls, most computer networks. Advantage: fastest two-way communication. Disadvantage: needs two channels or a more complex system, so it is costly."),
 ("4.1", "easy", "a",
  "What is data communication? Explain its five basic components and briefly describe how a message travels from sender to receiver.",
  "Data communication is the exchange of data (text, numbers, pictures, sound, video) between two or more devices through a transmission medium, following a set of rules.\n"
  "1. Message: the information to be sent, e.g. an e-mail, a file or a voice call.\n"
  "2. Sender (transmitter): the device that prepares and sends the message, e.g. computer, mobile phone, camera.\n"
  "3. Receiver: the device that receives the message, e.g. computer, phone, printer, television.\n"
  "4. Transmission medium: the path for the message, guided (twisted pair, coaxial, fibre optic cable) or unguided (radio, microwave, satellite, infrared).\n"
  "5. Protocol: the set of rules for communication, such as data format, speed and error checking, e.g. TCP/IP, HTTP. Without a common protocol devices cannot understand each other.\n"
  "Working: the sender converts the message into signals (an encoder/modem may be used); signals travel through the medium; the receiver decodes the signals back into the original message following the same protocol.\n"
  "Characteristics of good communication: delivery to the correct receiver, accuracy (no errors) and timeliness."),
 ("4.3", "medium", "a",
  "Explain serial and parallel data transmission in detail. Give two advantages and two disadvantages of each.",
  "Serial transmission: bits are sent one after another, one bit at a time, over a single channel or wire. Eight bits of a byte take eight time intervals. Examples: USB, Ethernet network cable, telephone line.\n"
  "Advantages of serial: 1. Needs only one wire (or pair), so it is cheap. 2. Suitable for long-distance communication with less interference between wires.\n"
  "Disadvantages of serial: 1. Slower, because bits are sent one by one. 2. Bits must be converted from parallel form inside the computer to serial form and back, which needs extra circuits.\n"
  "Parallel transmission: a group of bits (e.g. 8 bits of one byte) is sent at the same time, each bit on a separate wire. Examples: old printer (Centronics) cables, data buses inside the computer.\n"
  "Advantages of parallel: 1. Fast, because many bits move together. 2. Simple for short-distance links inside or near the computer.\n"
  "Disadvantages of parallel: 1. Needs many wires, so it is expensive. 2. Not suitable for long distances because bits can arrive at different times (skew) and wires interfere with each other (crosstalk)."),
 ("4.3", "hard", "a",
  "Explain synchronous and asynchronous transmission in detail and compare them. Give an example of each.",
  "Asynchronous transmission:\n"
  "1. Data is sent one character (byte) at a time.\n"
  "2. Each character is framed with a start bit (0) before it and one or more stop bits (1) after it, which tell the receiver where a character begins and ends.\n"
  "3. The time gap between characters can be different; no common clock is needed.\n"
  "4. Simple and cheap but slower, because extra start/stop bits are sent with every character. Example: data typed on a keyboard, communication with a mouse or a simple serial device.\n"
  "Synchronous transmission:\n"
  "1. Data is sent as a continuous stream in large blocks (frames) of many characters.\n"
  "2. There are no start and stop bits for each character; special synchronization (sync) characters or flags mark the blocks.\n"
  "3. Sender and receiver work with the same clock signal, so they stay in step.\n"
  "4. Faster and more efficient but needs more complex and costly equipment. Example: transfer of files between computers on a network, video conferencing.\n"
  "Comparison: asynchronous = character by character, irregular gaps, slower, cheaper; synchronous = block by block, regular timing, faster, costlier."),
 ("4.5", "medium", "a",
  "What are guided transmission media? Explain twisted pair cable, coaxial cable and fibre optic cable with their advantages and disadvantages.",
  "Guided media are cables that carry signals along a fixed physical path from sender to receiver.\n"
  "1. Twisted pair cable: two insulated copper wires twisted around each other; twisting reduces electrical interference. Types: unshielded (UTP) and shielded (STP). Used in telephone lines and LANs with RJ-45 connectors.\n"
  "Advantages: cheap, light and easy to install. Disadvantages: low bandwidth compared with other cables; affected by interference; short distance without repeaters.\n"
  "2. Coaxial cable: a central copper conductor, surrounded by insulation, a braided metal shield and a plastic outer jacket. Used for cable TV and older networks.\n"
  "Advantages: higher bandwidth than twisted pair; better protection from interference; longer distances. Disadvantages: thicker, heavier and more expensive than twisted pair; harder to install.\n"
  "3. Fibre optic cable: thin strands of glass or plastic that carry data as pulses of light, using total internal reflection; layers are core, cladding and jacket. Used for internet backbones and long-distance links.\n"
  "Advantages: very high bandwidth and speed; very long distances; no electromagnetic interference; secure and light. Disadvantages: expensive; difficult to install, join and repair; fragile."),
 ("4.6", "medium", "a",
  "What are unguided transmission media? Explain radio waves, microwaves, satellite communication and infrared with examples.",
  "Unguided (wireless) media send signals through air, water or space as electromagnetic waves without any physical cable.\n"
  "1. Radio waves: travel long distances in all directions and can pass through walls. Used for AM/FM radio, TV broadcast, mobile phones, Wi-Fi and walkie-talkies. They are easy to generate but can face interference.\n"
  "2. Microwaves: high-frequency waves that travel in straight lines (line of sight). Dish antennas are placed on high towers, and repeater towers are needed at regular distances because the Earth is curved. Used for long-distance telephone and TV links. Affected by bad weather and obstacles.\n"
  "3. Satellite communication: a communication satellite in orbit (geostationary, about 36,000 km above the equator) acts as a microwave relay station in space. An Earth station sends the signal up (uplink); the satellite amplifies it and sends it back down (downlink) to a large area. Used for TV channels, GPS, weather forecasting and communication with remote areas. Advantages: covers a very large area; Disadvantages: very costly and has a small delay.\n"
  "4. Infrared: short-range, line-of-sight waves that cannot pass through walls. Used in TV remote controls and some wireless mice and keyboards. Secure within a room but works only over a few metres."),
 ("4.7", "hard", "a",
  "What is a modem? Explain how it works. Describe amplitude modulation, frequency modulation and phase modulation.",
  "A modem (modulator–demodulator) is a device that allows computers to communicate over analog lines such as telephone or cable lines.\n"
  "Working: a computer produces digital signals (0s and 1s), but a telephone line carries analog signals. At the sender's end the modem modulates, i.e. changes the digital data into an analog signal by changing a carrier wave. "
  "The analog signal travels over the line. At the receiver's end another modem demodulates it, i.e. changes it back into digital data for the computer.\n"
  "Types: external, internal (card), DSL and cable modems, and wireless/mobile modems.\n"
  "Modulation means changing a property of a carrier wave according to the data.\n"
  "1. Amplitude modulation (AM): the height (strength) of the carrier wave is changed to show 0 and 1, while frequency stays the same; simple but easily affected by noise.\n"
  "2. Frequency modulation (FM): the number of waves per second (frequency) is changed — one frequency for 0 and another for 1, while amplitude stays the same; less affected by noise.\n"
  "3. Phase modulation (PM): the phase (starting position or timing) of the wave is shifted to show a change in data, while amplitude and frequency stay the same; efficient for high-speed modems."),
])

# ---------------------------------------------------------------- 5 Computer Networks
U[5] = dict(MCQ=[
 ("5.2", "easy", "A network that covers a city, such as a cable TV network, is called a:",
  ["MAN", "LAN", "PAN", "WAN"],
  "A Metropolitan Area Network spans a town or city."),
 ("5.3", "hard", "How many cables are needed to connect 5 computers in a full mesh topology?",
  ["10", "5", "20", "25"],
  "Number of links = n(n − 1) ÷ 2 = 5 × 4 ÷ 2 = 10."),
 ("5.3", "easy", "In which topology are all computers connected to a central hub or switch?",
  ["Star topology", "Bus topology", "Ring topology", "Mesh topology"],
  "In a star topology each computer has its own cable to the central device."),
 ("5.3", "easy", "In which topology are all computers connected to a single main cable called the backbone?",
  ["Bus topology", "Star topology", "Ring topology", "Tree topology"],
  "A bus topology uses one shared backbone cable with terminators at both ends."),
 ("5.3", "medium", "In which topology is every device connected directly to every other device?",
  ["Mesh topology", "Ring topology", "Bus topology", "Star topology"],
  "Full mesh gives a dedicated link between each pair of devices."),
 ("5.4", "medium", "Which device connects different networks and selects the best path for data to travel?",
  ["Router", "Hub", "Repeater", "Network interface card"],
  "Routers use IP addresses to forward data between networks, e.g. a home network and the internet."),
 ("5.4", "easy", "Which network device regenerates weak signals so they can travel a longer distance?",
  ["Repeater", "Gateway", "Switch", "Modem"],
  "A repeater receives a weak signal, strengthens it and sends it on."),
 ("5.4", "easy", "Which hardware is installed in a computer to connect it to a network?",
  ["Network interface card (NIC)", "Sound card", "Graphics card", "Power supply"],
  "The NIC (LAN card) provides the physical connection and has a unique MAC address."),
 ("5.5", "medium", "A network in which all computers have equal status and share resources directly without a server is called:",
  ["Peer-to-peer network", "Client-server network", "Wide area network", "Metropolitan area network"],
  "In a peer-to-peer network each computer can act both as client and as server."),
 ("5.6", "medium", "A private network inside an organization that uses internet technology and is available only to its employees is called an:",
  ["Intranet", "Internet", "Extranet", "Ethernet"],
  "An intranet is private to the organization; an extranet also lets selected outsiders in."),
 ("5.2", "easy", "A network formed by connecting a mobile phone to a Bluetooth headset is an example of a:",
  ["PAN", "LAN", "MAN", "WAN"],
  "A Personal Area Network connects devices around one person, within about 10 metres."),
 ("5.4", "hard", "Which network device connects two networks that use different protocols and converts data between them?",
  ["Gateway", "Hub", "Repeater", "Bridge"],
  "A gateway acts as a translator between networks with different protocols."),
], SHORT=[
 ("5.1", "easy", "Write four uses of computer networks.",
  "1. Resource sharing: printers, scanners and internet connection can be shared by many computers. "
  "2. File and data sharing: users can share and access files and databases from any connected computer. "
  "3. Communication: e-mail, chat, voice and video calls and video conferencing. "
  "4. Online services: online banking, shopping, education and booking tickets. "
  "Other uses: central backup of data and saving cost on hardware and software."),
 ("5.2", "easy", "Differentiate between LAN and WAN.",
  "LAN (Local Area Network) connects computers in a small area such as a room, building or campus (up to about 1 km); WAN (Wide Area Network) covers a large area such as a country or the whole world. "
  "A LAN has high data speed and few errors; a WAN is usually slower and has more errors. "
  "A LAN is cheap and owned by one organization; a WAN is costly and uses public lines, satellites or leased lines. "
  "Examples: a school computer lab (LAN); the internet or a bank's nationwide network (WAN)."),
 ("5.4", "medium", "Differentiate between a hub and a switch.",
  "Both are central devices that connect computers in a star-type LAN. "
  "A hub receives data and sends (broadcasts) it to all connected computers, whether or not they need it; a switch sends data only to the computer for which it is meant, using its MAC address. "
  "A hub causes more network traffic and collisions, so it is slower; a switch reduces traffic and is faster and more secure. "
  "Hubs are cheaper and older; switches are now commonly used."),
 ("5.5", "medium", "Differentiate between client-server and peer-to-peer networks.",
  "In a client-server network one or more powerful computers (servers) provide services and resources, and other computers (clients) request them; in a peer-to-peer network all computers are equal and share resources directly. "
  "Client-server networks have central control, better security and backup; peer-to-peer networks have no central control and each user manages their own computer. "
  "Client-server networks are costly and need a network administrator; peer-to-peer networks are cheap and easy to set up. "
  "Client-server suits large organizations; peer-to-peer suits small offices and homes (fewer than about 10 computers)."),
 ("5.6", "easy", "Differentiate between the internet, an intranet and an extranet.",
  "Internet: a worldwide public network of networks that anyone can use, e.g. for websites, e-mail and social media. "
  "Intranet: a private network of an organization that uses internet technology (web pages, e-mail) but is available only to its own employees. "
  "Extranet: part of an intranet that is opened to selected outside users such as suppliers, customers or partners, using passwords. "
  "So the internet is public, the intranet is private, and the extranet is private with limited outside access."),
 ("5.3", "medium", "Write two advantages and two disadvantages of star topology.",
  "Advantages: 1. If one computer or its cable fails, the rest of the network keeps working. 2. Easy to install, add or remove computers and find faults, because each computer has its own cable to the centre. "
  "Disadvantages: 1. If the central hub or switch fails, the whole network stops. 2. Needs more cable than a bus topology and the central device adds cost."),
 ("5.4", "medium", "Define a bridge and a gateway.",
  "Bridge: a network device that connects two LAN segments using the same protocol and makes them work as one network. It checks the destination address of data and passes it to the other segment only if needed, which reduces traffic. "
  "Gateway: a device (or software) that connects two networks using different protocols or architectures. It translates data from one protocol into another so that the networks can communicate, e.g. connecting a LAN to the internet or to a mainframe network."),
 ("5.3", "medium", "What is ring topology? Write two advantages and two disadvantages.",
  "In ring topology each computer is connected to two neighbouring computers so the cables form a closed loop; data travels around the ring in one direction from computer to computer until it reaches its destination. "
  "Advantages: 1. Every computer gets an equal chance to send data, so there are no collisions. 2. Performs well under heavy traffic and needs no central device. "
  "Disadvantages: 1. If one computer or cable breaks, the whole network can fail. 2. Adding or removing a computer disturbs the network, and faults are hard to find."),
], LONG=[
 ("5.2", "medium", "a",
  "What is WAN? Write three advantages and three disadvantages of WAN.",
  "WAN (Wide Area Network) is a network that covers a large geographical area such as a country, several countries or the whole world. It connects many LANs and MANs using telephone lines, leased lines, fibre optic cables, microwave links and satellites. "
  "Examples: the internet, the network of a bank connecting its branches all over Pakistan, airline reservation networks.\n"
  "Advantages:\n"
  "1. Covers a large area, so offices in different cities and countries can be connected and work together.\n"
  "2. Information, files and databases can be shared quickly with people far away; e.g. a bank account can be used from any branch or ATM.\n"
  "3. Supports communication services such as e-mail, video conferencing and online business, saving travel time and cost.\n"
  "Disadvantages:\n"
  "1. Very expensive to set up and maintain because it needs routers, leased lines or satellite links.\n"
  "2. Less secure: data passes through public networks, so there is more risk of hacking and viruses; firewalls and encryption are needed.\n"
  "3. Slower and more error-prone than a LAN and complex to manage, needing skilled staff."),
 ("5.1", "easy", "a",
  "What is a computer network? Explain the uses and advantages of computer networks in detail.",
  "A computer network is a group of two or more computers and other devices connected together through cables or wireless media so that they can communicate and share data and resources.\n"
  "1. Hardware sharing: one printer, scanner or storage device can be used by all computers, which saves money.\n"
  "2. Internet sharing: a single internet connection can be shared by all users.\n"
  "3. File and data sharing: files and databases can be accessed from any computer; e.g. all branches of a bank use the same customer data.\n"
  "4. Software sharing: software installed on a server can be used by many users, and network licences are cheaper.\n"
  "5. Communication: e-mail, chatting, voice and video calls and video conferencing between users.\n"
  "6. Central backup and security: data can be backed up on the server, and the administrator can control access with passwords.\n"
  "7. Online services: e-banking, e-commerce, online education, ticket booking and government services.\n"
  "8. Saves time and cost and makes teamwork easy, as many people can work on the same project."),
 ("5.2", "easy", "a",
  "Explain LAN, MAN and PAN with their features and examples.",
  "1. LAN (Local Area Network): connects computers within a small area such as a room, office building, school or campus (up to about 1 km).\n"
  "Features: high speed, low error rate, low cost, owned and managed by one organization; uses twisted pair cables, switches or Wi-Fi.\n"
  "Examples: a school computer lab, an office network, home Wi-Fi network.\n"
  "2. MAN (Metropolitan Area Network): covers a town or city, larger than a LAN but smaller than a WAN (roughly up to 50–100 km). It usually connects several LANs.\n"
  "Features: medium speed, uses fibre optic cables or wireless links, owned by a large organization, company or government.\n"
  "Examples: cable TV network of a city, a network connecting the branches of a university or bank in one city.\n"
  "3. PAN (Personal Area Network): connects devices around one person, within about 10 metres.\n"
  "Features: very small range, low cost, uses Bluetooth, infrared, USB or Wi-Fi.\n"
  "Examples: a mobile phone connected to a Bluetooth headset or smartwatch, a laptop connected to a wireless mouse and phone."),
 ("5.3", "medium", "a",
  "What is network topology? Explain bus, star and ring topologies with their advantages and disadvantages.",
  "Network topology is the physical or logical arrangement (layout) in which computers and devices are connected in a network.\n"
  "1. Bus topology: all computers are connected to one main cable called the backbone, with terminators at both ends; data sent by one computer travels along the whole cable.\n"
  "Advantages: needs less cable, cheap and easy to set up for small networks. Disadvantages: if the backbone breaks the whole network fails; performance falls and collisions increase as computers are added; faults are hard to find.\n"
  "2. Star topology: each computer is connected by its own cable to a central hub or switch.\n"
  "Advantages: failure of one computer does not affect others; easy to add or remove computers and to find faults. Disadvantages: if the hub/switch fails the whole network stops; needs more cable and is more costly than bus.\n"
  "3. Ring topology: each computer is connected to two neighbours, forming a closed loop; data passes from one computer to the next in one direction (often using a token).\n"
  "Advantages: no collisions, each computer gets an equal turn; works well under heavy load. Disadvantages: failure of one computer or cable can stop the whole network; adding or removing computers disturbs the network."),
 ("5.3", "hard", "a",
  "Explain mesh topology and tree topology with diagrams described in words. Give two advantages and two disadvantages of each.",
  "1. Mesh topology: every computer is connected directly to every other computer by a separate (dedicated) link. For n computers, the number of links needed is n(n − 1)/2; e.g. 4 computers need 4 × 3 ÷ 2 = 6 cables. "
  "In words, the diagram looks like every point joined to every other point by a line.\n"
  "Advantages: 1. Very reliable: if one link fails, data can take another path. 2. Dedicated links give fast, secure and private communication with no traffic problems.\n"
  "Disadvantages: 1. Needs a lot of cable and network ports, so it is very expensive. 2. Difficult to install and manage as the number of computers grows.\n"
  "Used in: the internet backbone and military networks where reliability is very important.\n"
  "2. Tree (hierarchical) topology: a combination of bus and star. Several star networks (each with its own hub/switch) are connected to a main backbone cable or root hub, forming a branch-like structure. "
  "In words, the diagram looks like an upside-down tree: a root at the top, branches (hubs) below it and computers as leaves.\n"
  "Advantages: 1. Easy to expand by adding new branches. 2. Faults can be found and fixed branch by branch, and each branch can be managed separately.\n"
  "Disadvantages: 1. If the backbone or root hub fails, large parts of the network stop. 2. Needs a lot of cable and is more complex and costly to set up.\n"
  "Used in: large organizations and schools with departments on different floors."),
 ("5.4", "medium", "a",
  "Explain the following network devices: network interface card (NIC), hub, switch, repeater, bridge, router and gateway.",
  "1. Network interface card (NIC): an expansion card (or built-in chip) that connects a computer to a network by cable or wireless; each NIC has a unique physical (MAC) address.\n"
  "2. Hub: a simple central device in a star network that receives data from one computer and sends it to all other computers; this causes extra traffic.\n"
  "3. Switch: a smarter central device that sends data only to the computer it is meant for, using MAC addresses; it is faster and more secure than a hub.\n"
  "4. Repeater: receives a weak or noisy signal, regenerates (strengthens) it and sends it on, so the network can cover a longer distance.\n"
  "5. Bridge: connects two LAN segments that use the same protocol and passes data between them only when needed, reducing traffic.\n"
  "6. Router: connects different networks (e.g. a LAN with the internet) and chooses the best path for data packets using IP addresses.\n"
  "7. Gateway: connects networks that use different protocols and translates data from one format/protocol to another so they can communicate.\n"
  "Together these devices allow computers to join networks, extend them and link them with each other."),
 ("5.5", "medium", "a",
  "Explain client-server and peer-to-peer networks. Give two advantages and two disadvantages of each.",
  "1. Client-server network: one or more powerful central computers called servers provide services (files, printing, e-mail, web pages, databases) to other computers called clients, which request these services. Example: a bank, university or company network; websites on the internet.\n"
  "Advantages: 1. Central control: data security, user accounts and backup are managed in one place by the administrator. 2. Suitable for large networks; resources and data are easy to find and update.\n"
  "Disadvantages: 1. Expensive: servers, server software and trained staff are needed. 2. If the server fails, clients cannot use its services.\n"
  "2. Peer-to-peer (P2P) network: all computers have equal status; each computer can act as both client and server and shares its own files and printer directly with others. Example: a few computers in a home or small office sharing files and a printer.\n"
  "Advantages: 1. Cheap and easy to set up, no dedicated server or administrator needed. 2. Failure of one computer does not stop the whole network.\n"
  "Disadvantages: 1. Poor security and no central backup; each user controls their own computer. 2. Becomes slow and hard to manage as the number of computers increases."),
])

# ---------------------------------------------------------------- 6 Computer Security and Ethics
U[6] = dict(MCQ=[
 ("6.5", "easy", "Gaining unauthorized access to someone else's computer system or data is called:",
  ["Hacking", "Backup", "Formatting", "Booting"],
  "Hacking means breaking into a computer system without permission."),
 ("6.4", "easy", "Software used to detect and remove viruses from a computer is called:",
  ["Antivirus", "Spreadsheet", "Operating system", "Compiler"],
  "Antivirus programs such as Avast, Kaspersky and Windows Defender scan for and remove malware."),
 ("6.2", "medium", "A malicious program that copies itself and spreads through a network without attaching to any file is a:",
  ["Worm", "Trojan horse", "Spyware", "Firewall"],
  "Unlike a virus, a worm is a standalone program that spreads by itself over networks."),
 ("6.2", "medium", "A harmful program that looks like useful software but damages the computer or steals data when run is a:",
  ["Trojan horse", "Worm", "Firewall", "Utility program"],
  "Like the wooden horse of the story, a Trojan hides its harmful purpose behind a useful appearance."),
 ("6.2", "easy", "Software that secretly collects information about a user's activities and sends it to others is called:",
  ["Spyware", "Antivirus", "Freeware", "Firmware"],
  "Spyware secretly monitors the user, e.g. recording websites visited or passwords typed."),
 ("6.4", "medium", "A hardware or software system that monitors and blocks unauthorized traffic between a computer network and the internet is a:",
  ["Firewall", "Router", "Modem", "Repeater"],
  "A firewall checks incoming and outgoing data against security rules."),
 ("6.6", "easy", "Illegal copying, sharing or selling of software without the owner's permission is called:",
  ["Software piracy", "Software testing", "Software installation", "Software updating"],
  "Software piracy breaks copyright law and causes loss to developers."),
 ("6.2", "hard", "The Brain virus of 1986, often called the first virus for IBM PCs, was created in which country?",
  ["Pakistan", "United States", "India", "Germany"],
  "It was written in Lahore by the brothers Basit and Amjad Farooq Alvi."),
 ("6.4", "medium", "Which of the following is the strongest password?",
  ["Kp9#rT@2qL", "123456", "password", "ali2010"],
  "A strong password is long and mixes capital and small letters, digits and symbols."),
 ("6.4", "easy", "An extra copy of data kept in another place so that it can be recovered if the original is lost is called a:",
  ["Backup", "Virus", "Shortcut", "Template"],
  "Backups on external drives or cloud storage protect against data loss."),
 ("6.6", "medium", "The legal right that protects the original work of an author, programmer or artist from being copied without permission is:",
  ["Copyright", "Hacking", "Freeware", "Encryption"],
  "Copyright gives the creator the exclusive right to copy, sell and distribute the work."),
 ("6.3", "medium", "Which of the following is a common symptom of a virus-infected computer?",
  ["The computer becomes unusually slow", "Programs open faster than before", "The screen becomes brighter", "The battery charges more quickly"],
  "Viruses use memory and processor time and corrupt files, so the computer slows down and may crash."),
], SHORT=[
 ("6.3", "easy", "Write four ways through which computer viruses spread.",
  "1. Infected removable media: USB flash drives, memory cards, CDs/DVDs used on an infected computer. "
  "2. E-mail attachments and links from unknown or fake senders. "
  "3. Downloading files, games, pirated software or cracks from untrusted websites. "
  "4. Computer networks and the internet: shared folders on a LAN, infected websites and pop-up ads. "
  "Other ways: Bluetooth or messaging apps sharing infected files."),
 ("6.3", "easy", "Write four symptoms of a virus-infected computer.",
  "1. The computer becomes very slow, hangs or restarts by itself. "
  "2. Files or folders are deleted, damaged or renamed, or unknown files and shortcuts appear. "
  "3. Strange messages, pop-ups or advertisements appear on the screen. "
  "4. Programs do not open, or the free storage space decreases without reason. "
  "Others: the antivirus is disabled, the browser home page changes, or there is unusual network activity."),
 ("6.2", "medium", "Differentiate between a computer virus and a worm.",
  "A virus is a malicious program that attaches itself to a file or program and spreads only when that infected file is opened or run by the user. "
  "A worm is a standalone malicious program that does not need a host file; it copies itself and spreads automatically through networks and the internet. "
  "A virus mainly damages or deletes files; a worm mainly uses up network bandwidth and memory, making systems slow. "
  "Example: the Brain virus (virus) and ILOVEYOU (spread as a worm through e-mail)."),
 ("6.4", "medium", "What is a firewall? How does it protect a computer?",
  "A firewall is a security system, in hardware or software form, placed between a computer or private network and the internet. "
  "It checks every incoming and outgoing data packet against a set of security rules. "
  "It allows safe, permitted traffic and blocks unauthorized or suspicious traffic, so hackers and some malware cannot enter. "
  "Example: Windows Defender Firewall; routers also have built-in firewalls."),
 ("6.5", "medium", "Differentiate between a hacker and a cracker.",
  "A hacker is a person with deep knowledge of computers and networks who finds and gets into weaknesses in a system; ethical (white-hat) hackers do this with permission to test and improve security. "
  "A cracker is a person who breaks into computer systems illegally with bad intention, e.g. to steal data, damage systems, or break software copy protection. "
  "So hacking may be legal when authorized, while cracking is always illegal and harmful. "
  "Both unauthorized hacking and cracking are cyber crimes under the law of Pakistan (PECA 2016)."),
 ("6.6", "medium", "What is software piracy? Write three of its common forms.",
  "Software piracy is the illegal copying, distribution, selling or use of software without the permission (licence) of its owner. "
  "Forms: 1. Copying software onto more computers than the licence allows. "
  "2. Selling or buying counterfeit CDs/DVDs of software. "
  "3. Downloading cracked software or using key generators and cracks from the internet. "
  "Piracy causes financial loss to software companies and the pirated software may contain viruses."),
 ("6.4", "easy", "Write four guidelines for creating a strong password.",
  "1. Use at least 8 to 12 characters; longer is better. "
  "2. Mix capital and small letters, numbers and special symbols such as @, #, !. "
  "3. Do not use personal information like your name, date of birth, phone number or common words such as password or 123456. "
  "4. Use different passwords for different accounts, change them from time to time and never share them with others."),
 ("6.6", "easy", "What is computer ethics? Write four rules of computer ethics.",
  "Computer ethics is a set of moral principles that guide the right and responsible use of computers and the internet. "
  "Rules: 1. Do not use a computer to harm other people or their data. "
  "2. Do not access or read other people's files, e-mails or accounts without permission. "
  "3. Do not copy or use software and other content illegally; respect copyright. "
  "4. Do not use computers to steal, cheat or spread false information; be polite and respect others' privacy online."),
], LONG=[
 ("6.2", "medium", "a",
  "What is malware? Explain computer virus, worm, Trojan horse and spyware.",
  "Malware (malicious software) is any program written to harm a computer, steal data or disturb its normal working without the user's knowledge.\n"
  "1. Computer virus: a program that attaches itself to files or programs and spreads when the infected file is run. It can delete or corrupt files, slow down the computer or display messages. It needs the user's action to spread, e.g. Brain virus (1986, Pakistan).\n"
  "2. Worm: a standalone program that copies itself and spreads automatically through networks and the internet without a host file or user action. It uses up memory and bandwidth and can slow or crash networks, e.g. ILOVEYOU, Blaster.\n"
  "3. Trojan horse: a harmful program that pretends to be useful software such as a game, utility or free tool. When installed it may steal passwords, open a back door for hackers or damage data. It does not copy itself.\n"
  "4. Spyware: software that secretly watches the user's activities, such as websites visited and keys pressed (keyloggers), and sends the information to others. It can steal bank details and passwords and often comes with free software.\n"
  "Other malware: adware shows unwanted advertisements; ransomware locks files and demands payment.\n"
  "Protection: install updated antivirus, avoid unknown downloads and attachments, use a firewall."),
 ("6.4", "medium", "a",
  "What is computer security? Explain five measures to protect a computer and its data.",
  "Computer security means protecting computer hardware, software and data from theft, damage, unauthorized access and malware.\n"
  "1. Antivirus software: install a reliable antivirus (e.g. Windows Defender, Avast, Kaspersky), keep it updated and scan the computer and USB drives regularly to detect and remove viruses.\n"
  "2. Firewall: keep a firewall turned on to monitor network traffic and block unauthorized access from the internet.\n"
  "3. Strong passwords: use long passwords with letters, numbers and symbols; do not share them and change them regularly; use two-step verification where possible.\n"
  "4. Regular backup: keep copies of important data on an external drive or cloud storage so that it can be recovered after virus attack, theft or hard-disk failure.\n"
  "5. Software updates: update the operating system and programs regularly, because updates fix security weaknesses.\n"
  "Other measures: do not open unknown e-mail attachments or links; download software only from trusted sources; avoid pirated software; lock the computer when leaving it; use a UPS against power failure; physically secure computers in locked rooms."),
 ("6.3", "easy", "a",
  "Explain the ways by which computer viruses spread and describe the symptoms of a virus-infected computer.",
  "Ways viruses spread:\n"
  "1. Removable storage: infected USB flash drives, memory cards and CDs/DVDs carry viruses from one computer to another.\n"
  "2. E-mail: infected attachments or links in e-mails, often from fake senders.\n"
  "3. Internet downloads: pirated software, cracks, free games and files from untrusted websites.\n"
  "4. Networks: shared folders and files on a LAN; worms spread automatically through networks.\n"
  "5. Infected websites, pop-ups and fake advertisements; social media and messaging apps sharing infected files.\n"
  "Symptoms of infection:\n"
  "1. The computer becomes slow, freezes or restarts by itself.\n"
  "2. Files and folders disappear, get corrupted or are replaced by shortcuts; unknown files appear.\n"
  "3. Strange messages, sounds or pop-up advertisements appear.\n"
  "4. Programs fail to open or crash often; the antivirus may stop working.\n"
  "5. Hard disk space decreases without reason, and the browser home page changes by itself.\n"
  "If these symptoms appear, the computer should be scanned with an updated antivirus."),
 ("6.5", "hard", "a",
  "What is cyber crime? Explain five types of cyber crime and write how people can protect themselves from it.",
  "Cyber crime is any illegal activity carried out using computers, mobile phones, networks or the internet. In Pakistan, such crimes are dealt with under the Prevention of Electronic Crimes Act (PECA) 2016.\n"
  "Types:\n"
  "1. Hacking: gaining unauthorized access to computers or accounts to steal or damage data.\n"
  "2. Phishing: sending fake e-mails, SMS or websites that look like a real bank or company to trick people into giving passwords or card details.\n"
  "3. Identity theft: stealing someone's personal information (name, CNIC details, passwords) to pretend to be them and commit fraud.\n"
  "4. Online fraud: cheating people through fake online shopping, lotteries, prizes or job offers to take their money.\n"
  "5. Cyber bullying and harassment: threatening, insulting or blackmailing people online or spreading their private pictures.\n"
  "6. Spreading viruses and malware, and software piracy, are also cyber crimes.\n"
  "Protection: use strong passwords and two-step verification; never share passwords, PINs or OTP codes; do not click unknown links or attachments; check website addresses before entering details; keep antivirus and software updated; keep privacy settings on social media; report cyber crimes to the authorities (FIA cyber crime wing / NCCIA)."),
 ("6.6", "medium", "a",
  "Explain computer ethics. Describe copyright, software piracy and privacy as ethical issues in the use of computers.",
  "Computer ethics is the set of moral rules that guide people to use computers and the internet honestly, responsibly and without harming others.\n"
  "1. Copyright: a legal right given to the creator of original work such as software, books, music, pictures and videos. Others cannot copy, sell or distribute the work without permission. Respecting copyright means buying licensed software, giving credit when using others' work and not copying content illegally (plagiarism).\n"
  "2. Software piracy: illegal copying, sharing, selling or downloading of software without a licence, e.g. using cracked software or counterfeit CDs. It is unethical because it causes financial loss to developers, discourages new software, is punishable by law, and pirated copies may carry viruses and get no updates.\n"
  "3. Privacy: the right of a person to keep personal information (address, phone, pictures, messages, bank details) safe from others. Ethical users do not read others' e-mails or files, do not share others' pictures or information without permission, and organizations must protect customers' data.\n"
  "Other ethical rules: do not use computers for hacking, fraud or spreading false information; be polite online; use resources of school or office only for permitted work."),
])
