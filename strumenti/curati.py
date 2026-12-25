"""Processori aggiunti a mano: storici, console, server ARM, RISC-V, mainframe, Apple.

STORICI: nome | anno | core | thread | isa | microarchitettura | nm | GHz | W | MIPS | tipo | formato | so
La potenza degli storici e' stimata dai MIPS dichiarati all'epoca (1 punto PassMark ~ 20 MIPS),
quindi e' un ordine di grandezza e viene sempre segnata come stima.
SPECIALI: come sopra, ma al posto dei MIPS c'e' l'indice di potenza stimato o misurato (M = misurato).
"""

STORICI = """
Intel 4004|1971|1|1|4 bit|MCS-4|10 µm|0.00074|1|0.092|e||e|nessuno
Intel 4040|1974|1|1|4 bit|MCS-40|10 µm|0.00074|1|0.092|e||e|nessuno
Intel 8008|1972|1|1|8 bit|8008|10 µm|0.0008|1|0.08|e||e|nessuno
Intel 8080|1974|1|1|8 bit|8080|6 µm|0.002|1.5|0.29|u||d|cpm
Intel 8085|1976|1|1|8 bit|8085|3 µm|0.003|1.5|0.37|e||e|cpm
Intel 8086|1978|1|1|x86 (16 bit)|8086|3 µm|0.005|1.8|0.33|u||d|dos
Intel 8088|1979|1|1|x86 (16 bit)|8086|3 µm|0.005|1.8|0.3|u||d|dos
Intel 80186|1982|1|1|x86 (16 bit)|80186|3 µm|0.008|3|1|e||e|dos
Intel 80286|1982|1|1|x86 (16 bit)|80286|1,5 µm|0.012|3|1.28|u||d|dos
Intel 80386DX 16|1985|1|1|x86 (32 bit)|i386|1,5 µm|0.016|2|2.15|u||d|win31
Intel 80386DX 33|1989|1|1|x86 (32 bit)|i386|1 µm|0.033|2|4.3|u||d|win31
Intel 80386SX 16|1988|1|1|x86 (32 bit)|i386|1,5 µm|0.016|2|1.9|u||d|win31
Intel 80486DX 25|1989|1|1|x86 (32 bit)|i486|1 µm|0.025|3|8.7|u||d|win31
Intel 80486DX 33|1990|1|1|x86 (32 bit)|i486|1 µm|0.033|3.5|11.1|u||d|win31
Intel 80486DX 50|1991|1|1|x86 (32 bit)|i486|0,8 µm|0.05|5|17|u||d|win31
Intel 80486SX 25|1991|1|1|x86 (32 bit)|i486|1 µm|0.025|3|8.5|u||d|win31
Intel 80486DX2 66|1992|1|1|x86 (32 bit)|i486|0,8 µm|0.066|5|25.6|u|g|d|win95
Intel 80486DX4 100|1994|1|1|x86 (32 bit)|i486|0,6 µm|0.1|5|40|u|g|d|win95
Intel i860|1989|1|1|RISC (32 bit)|i860 XR|1 µm|0.04|3|25|w||d|unix
Intel i960|1988|1|1|RISC (32 bit)|i960|1,5 µm|0.02|2|7.5|e||e|nessuno
Intel Pentium 60|1993|1|1|x86 (32 bit)|P5|0,8 µm|0.06|14.6|113|u|g|d|win95
Intel Pentium 66|1993|1|1|x86 (32 bit)|P5|0,8 µm|0.066|16|124|u|g|d|win95
Intel Pentium 75|1994|1|1|x86 (32 bit)|P54C|0,6 µm|0.075|8|141|u||p|win95
Intel Pentium 90|1994|1|1|x86 (32 bit)|P54C|0,6 µm|0.09|9|169|u|g|d|win95
Intel Pentium 100|1994|1|1|x86 (32 bit)|P54C|0,6 µm|0.1|10.1|188|u|g|d|win95
Intel Pentium 133|1995|1|1|x86 (32 bit)|P54CS|0,35 µm|0.133|11.2|250|u|g|d|win95
Intel Pentium 166|1996|1|1|x86 (32 bit)|P54CS|0,35 µm|0.166|14.5|312|u|g|d|win95
Intel Pentium 200|1996|1|1|x86 (32 bit)|P54CS|0,35 µm|0.2|15.5|376|u|g|d|win95
Intel Pentium MMX 166|1997|1|1|x86 (32 bit)|P55C|0,35 µm|0.166|13.1|340|u|g|d|win98
Intel Pentium MMX 200|1997|1|1|x86 (32 bit)|P55C|0,35 µm|0.2|15.7|410|u|g|d|win98
Intel Pentium MMX 233|1997|1|1|x86 (32 bit)|P55C|0,35 µm|0.233|17|478|u|g|d|win98
Intel Pentium Pro 150|1995|1|1|x86 (32 bit)|P6|0,5 µm|0.15|29.2|405|s|w|d|winnt
Intel Pentium Pro 200|1995|1|1|x86 (32 bit)|P6|0,35 µm|0.2|35|541|s|w|d|winnt
Intel Pentium II 233|1997|1|1|x86 (32 bit)|P6 (Klamath)|0,35 µm|0.233|34.8|680|u|g|d|win98
Intel Pentium II 266|1997|1|1|x86 (32 bit)|P6 (Klamath)|0,35 µm|0.266|38.2|776|u|g|d|win98
Intel Pentium II 300|1997|1|1|x86 (32 bit)|P6 (Klamath)|0,35 µm|0.3|43|875|u|g|d|win98
Intel Pentium II 350|1998|1|1|x86 (32 bit)|P6 (Deschutes)|0,25 µm|0.35|21.5|1050|u|g|d|win98
Intel Pentium II 400|1998|1|1|x86 (32 bit)|P6 (Deschutes)|0,25 µm|0.4|24.3|1200|u|g|d|win98
Intel Pentium II 450|1998|1|1|x86 (32 bit)|P6 (Deschutes)|0,25 µm|0.45|27.1|1350|u|g|d|win98
Intel Pentium II Xeon 400|1998|1|1|x86 (32 bit)|P6 (Drake)|0,25 µm|0.4|30.8|1240|s||s|winnt
Intel Celeron 266|1998|1|1|x86 (32 bit)|P6 (Covington)|0,25 µm|0.266|16.6|640|u||d|win98
Intel Celeron 300A|1998|1|1|x86 (32 bit)|P6 (Mendocino)|0,25 µm|0.3|19.1|860|u|g|d|win98
Intel Celeron 466|1999|1|1|x86 (32 bit)|P6 (Mendocino)|0,25 µm|0.466|25.6|1330|u||d|win98
Intel Pentium III 450|1999|1|1|x86 (32 bit)|P6 (Katmai)|0,25 µm|0.45|25.3|1540|u|g|d|win98
Intel Pentium III 500|1999|1|1|x86 (32 bit)|P6 (Katmai)|0,25 µm|0.5|28|1710|u|g|d|win98
Intel Pentium III 600|1999|1|1|x86 (32 bit)|P6 (Katmai)|0,25 µm|0.6|34.5|2054|u|g|d|win98
Intel Itanium 800|2001|1|1|IA-64 (64 bit)|Merced|180 nm|0.8|130|2500|s||s|itanium
Intel Itanium 2 1.5 GHz|2003|1|1|IA-64 (64 bit)|Madison|130 nm|1.5|130|6500|s||s|itanium
Intel XScale PXA250|2002|1|1|ARMv5 (32 bit)|XScale|180 nm|0.4|0.75|480|t||m|tascabile
Intel XScale PXA270|2004|1|1|ARMv5 (32 bit)|XScale|180 nm|0.624|0.9|800|t||m|tascabile
Intel 8051|1980|1|1|8 bit|MCS-51|3,5 µm|0.012|0.5|1|e||e|nessuno
AMD Am286|1983|1|1|x86 (16 bit)|80286|1,5 µm|0.016|3|1.8|u||d|dos
AMD Am386DX-40|1991|1|1|x86 (32 bit)|Am386|0,8 µm|0.04|2|5.2|u|g|d|win31
AMD Am486DX2-80|1994|1|1|x86 (32 bit)|Am486|0,5 µm|0.08|4|31|u|g|d|win95
AMD Am486DX4-100|1994|1|1|x86 (32 bit)|Am486|0,5 µm|0.1|4|40|u|g|d|win95
AMD Am5x86-133|1995|1|1|x86 (32 bit)|Am486|0,35 µm|0.133|4|54|u|g|d|win95
AMD K5 PR133|1996|1|1|x86 (32 bit)|K5|0,35 µm|0.1|14|220|u||d|win95
AMD K5 PR166|1997|1|1|x86 (32 bit)|K5|0,35 µm|0.117|16.4|260|u||d|win95
AMD K6 200|1997|1|1|x86 (32 bit)|K6|0,35 µm|0.2|20|560|u|g|d|win98
AMD K6 233|1997|1|1|x86 (32 bit)|K6|0,35 µm|0.233|28.3|650|u|g|d|win98
AMD K6-2 300|1998|1|1|x86 (32 bit)|K6-2 (Chomper)|0,25 µm|0.3|17.2|840|u|g|d|win98
AMD K6-2 350|1998|1|1|x86 (32 bit)|K6-2 (Chomper)|0,25 µm|0.35|20|980|u|g|d|win98
AMD K6-2 450|1999|1|1|x86 (32 bit)|K6-2 (Chomper Extended)|0,25 µm|0.45|18.8|1260|u|g|d|win98
AMD K6-2 500|1999|1|1|x86 (32 bit)|K6-2 (Chomper Extended)|0,25 µm|0.5|20.8|1400|u|g|d|win98
AMD K6-III 400|1999|1|1|x86 (32 bit)|K6-III (Sharptooth)|0,25 µm|0.4|18.1|1300|u|g|d|win98
AMD K6-III 450|1999|1|1|x86 (32 bit)|K6-III (Sharptooth)|0,25 µm|0.45|20.2|1450|u|g|d|win98
AMD Athlon 500|1999|1|1|x86 (32 bit)|K7 (Argon)|0,25 µm|0.5|42|1500|u|g|d|win98
AMD Athlon 700|1999|1|1|x86 (32 bit)|K7 (Argon)|0,25 µm|0.7|50|2100|u|g|d|win98
AMD Athlon 1000|2000|1|1|x86 (32 bit)|K7 (Thunderbird)|180 nm|1|54|2970|u|g|d|win98
AMD Athlon 1400|2001|1|1|x86 (32 bit)|K7 (Thunderbird)|180 nm|1.4|72|4150|u|g|d|winxp
AMD Duron 600|2000|1|1|x86 (32 bit)|K7 (Spitfire)|180 nm|0.6|27.4|1700|u||d|win98
AMD Duron 800|2000|1|1|x86 (32 bit)|K7 (Spitfire)|180 nm|0.8|35.4|2270|u||d|win98
AMD Duron 1200|2001|1|1|x86 (32 bit)|K7 (Morgan)|180 nm|1.2|54.7|3500|u||d|winxp
Cyrix Cx486DLC|1992|1|1|x86 (32 bit)|Cx486|0,8 µm|0.033|3|8|u||d|win31
Cyrix 5x86-120|1995|1|1|x86 (32 bit)|M1sc|0,65 µm|0.12|3.6|72|u||d|win95
Cyrix 6x86 P166+|1996|1|1|x86 (32 bit)|M1|0,65 µm|0.133|24|260|u||d|win95
Cyrix MediaGX 200|1997|1|1|x86 (32 bit)|MediaGX|0,35 µm|0.2|7.5|250|u||d|win98
Cyrix MII-300|1998|1|1|x86 (32 bit)|M2|0,35 µm|0.233|19|520|u||d|win98
NexGen Nx586|1994|1|1|x86 (32 bit)|Nx586|0,5 µm|0.093|16|170|u||d|win95
IDT WinChip C6 200|1997|1|1|x86 (32 bit)|WinChip|0,35 µm|0.2|13|300|u||d|win98
Rise mP6 266|1998|1|1|x86 (32 bit)|mP6|0,25 µm|0.2|9|420|u||d|win98
Transmeta Crusoe TM5600|2000|1|1|x86 (32 bit)|Crusoe (VLIW)|180 nm|0.6|6|900|u||p|win98
Transmeta Crusoe TM5800|2001|1|1|x86 (32 bit)|Crusoe (VLIW)|130 nm|0.867|6.5|1400|u||p|winxp
Transmeta Efficeon TM8600|2003|1|1|x86 (32 bit)|Efficeon (VLIW)|130 nm|1|12|2100|u||p|winxp
Zilog Z80|1976|1|1|8 bit|Z80|4 µm|0.0025|1|0.36|u|g|d|cpm
Zilog Z80A|1978|1|1|8 bit|Z80|4 µm|0.004|1|0.58|u|g|d|basic
Zilog Z8000|1979|1|1|16 bit|Z8000|4 µm|0.004|1.5|0.6|w||d|unix
MOS Technology 6502|1975|1|1|8 bit|6502|8 µm|0.001|0.5|0.43|u|g|d|basic
MOS Technology 6510|1982|1|1|8 bit|6502|5 µm|0.001|0.5|0.43|u|g|d|basic
Ricoh 2A03|1983|1|1|8 bit|6502|3 µm|0.00179|0.5|0.77|g||c|console
WDC 65C816|1985|1|1|16 bit|65C816|3 µm|0.0028|0.3|1|u|g|d|basic
Motorola 6800|1974|1|1|8 bit|6800|6 µm|0.001|1|0.2|e|u|e|nessuno
Motorola 6809|1978|1|1|8 bit|6809|5 µm|0.001|1|0.42|u|g|d|basic
Motorola 68000|1979|1|1|68k (32 bit)|68000|3,5 µm|0.008|1.5|1.4|u|g|d|amiga
Motorola 68010|1982|1|1|68k (32 bit)|68010|3 µm|0.01|1.5|1.9|w||d|unix
Motorola 68020|1984|1|1|68k (32 bit)|68020|2 µm|0.016|1.75|4.05|w|u|d|amiga
Motorola 68030|1987|1|1|68k (32 bit)|68030|1,2 µm|0.025|2.6|9|w|u|d|amiga
Motorola 68040|1990|1|1|68k (32 bit)|68040|0,8 µm|0.025|6|22|w|u|d|amiga
Motorola 68060|1994|1|1|68k (32 bit)|68060|0,6 µm|0.05|3.9|88|w|u|d|amiga
Motorola 88100|1988|1|1|RISC (32 bit)|88000|1,5 µm|0.02|1.5|17|w||d|unix
RCA 1802|1976|1|1|8 bit|COSMAC|5 µm|0.002|0.03|0.12|e||e|nessuno
Texas Instruments TMS1000|1974|1|1|4 bit|TMS1000|8 µm|0.0004|0.1|0.05|e||e|nessuno
Texas Instruments TMS9900|1976|1|1|16 bit|TMS9900|4 µm|0.003|1|0.2|u||d|basic
Fairchild F8|1975|1|1|8 bit|F8|5 µm|0.002|1|0.2|e|g|e|nessuno
National Semiconductor NS32016|1982|1|1|32 bit|NS32000|3,5 µm|0.01|1.5|0.9|w||d|unix
Inmos T800|1987|1|1|32 bit|Transputer|1,5 µm|0.02|1|10|w||d|nessuno
Hitachi SH-1|1992|1|1|SuperH (32 bit)|SH-1|0,8 µm|0.02|0.5|16|e||e|nessuno
Hitachi SH-2 (Sega Saturn)|1994|2|2|SuperH (32 bit)|SH-2|0,8 µm|0.0286|1|50|g||c|console
Hitachi SH-4 (Dreamcast)|1998|1|1|SuperH (32 bit)|SH-4|0,25 µm|0.2|1.5|360|g||c|console
NEC V20|1984|1|1|x86 (16 bit)|V20|2 µm|0.008|0.5|0.7|u||p|dos
NEC VR4300 (Nintendo 64)|1996|1|1|MIPS (64 bit)|R4300i|0,35 µm|0.094|1.8|125|g||c|console
Sony R3000A (PlayStation)|1994|1|1|MIPS (32 bit)|R3000|0,5 µm|0.034|1|30|g||c|console
Sony Emotion Engine (PlayStation 2)|2000|1|1|MIPS (64 bit)|R5900|180 nm|0.295|15|450|g||c|console
IBM Gekko (GameCube)|2001|1|1|PowerPC (32 bit)|PowerPC 750CXe|180 nm|0.485|4.9|1125|g||c|console
IBM Broadway (Wii)|2006|1|1|PowerPC (32 bit)|PowerPC 750CL|90 nm|0.729|5|1690|g||c|console
IBM ROMP|1986|1|1|RISC (32 bit)|ROMP|2 µm|0.006|2|2|w||d|unix
IBM POWER1|1990|1|1|POWER (32 bit)|POWER1|1 µm|0.03|15|34|w|s|d|aix
IBM POWER2|1993|1|1|POWER (32 bit)|POWER2|0,45 µm|0.0715|40|180|s|w|s|aix
IBM POWER3|1998|1|1|PowerPC (64 bit)|POWER3|0,22 µm|0.2|40|600|s|w|s|aix
IBM POWER4|2001|2|2|PowerPC (64 bit)|POWER4|180 nm|1.3|115|9000|s||s|aix
IBM POWER5|2004|2|4|PowerPC (64 bit)|POWER5|130 nm|1.9|120|15000|s||s|aix
IBM POWER6|2007|2|4|PowerPC (64 bit)|POWER6|65 nm|4.7|160|32000|s||s|aix
PowerPC 601|1993|1|1|PowerPC (32 bit)|PowerPC 601|0,6 µm|0.08|9|157|u|w|d|macos9
PowerPC 603e|1995|1|1|PowerPC (32 bit)|PowerPC 603|0,5 µm|0.2|4|282|u||p|macos9
PowerPC 604e|1996|1|1|PowerPC (32 bit)|PowerPC 604|0,35 µm|0.2|18|350|w|u|d|macos9
PowerPC G3 750|1997|1|1|PowerPC (32 bit)|PowerPC 750|0,25 µm|0.266|5|600|u||d|macos9
PowerPC G4 7400|1999|1|1|PowerPC (32 bit)|PowerPC 74xx|0,2 µm|0.45|8|1090|w|u|d|osxppc
PowerPC G4 7455|2002|1|1|PowerPC (32 bit)|PowerPC 74xx|180 nm|1|21|2300|w|u|d|osxppc
PowerPC G4 7447A|2004|1|1|PowerPC (32 bit)|PowerPC 74xx|130 nm|1.5|18|3500|u||p|osxppc
PowerPC G5 970|2003|1|1|PowerPC (64 bit)|PowerPC 970|130 nm|2|66|6000|w|u|d|osxppc
PowerPC G5 970FX|2004|1|1|PowerPC (64 bit)|PowerPC 970|90 nm|2.5|80|7500|w|u|d|osxppc
PowerPC G5 970MP|2005|2|2|PowerPC (64 bit)|PowerPC 970|90 nm|2.5|100|14500|w|u|d|osxppc
DEC Alpha 21064|1992|1|1|Alpha (64 bit)|EV4|0,75 µm|0.15|23|300|w|s|d|vms
DEC Alpha 21164|1995|1|1|Alpha (64 bit)|EV5|0,5 µm|0.3|56|750|w|s|d|vms
DEC Alpha 21264|1998|1|1|Alpha (64 bit)|EV6|0,35 µm|0.6|109|2000|s|w|s|vms
DEC Alpha 21364|2003|1|1|Alpha (64 bit)|EV7|180 nm|1.15|155|4500|s||s|vms
DEC MicroVAX 78032|1985|1|1|VAX (32 bit)|MicroVAX II|3 µm|0.005|3|0.9|s|w|s|vms
MIPS R2000|1985|1|1|MIPS (32 bit)|R2000|2 µm|0.015|2|9|w||d|unix
MIPS R3000|1988|1|1|MIPS (32 bit)|R3000|1,2 µm|0.033|3|28|w||d|unix
MIPS R4000|1991|1|1|MIPS (64 bit)|R4000|1 µm|0.1|12|85|w||d|unix
MIPS R8000|1994|1|1|MIPS (64 bit)|R8000|0,7 µm|0.075|13|180|w|s|d|unix
MIPS R10000|1996|1|1|MIPS (64 bit)|R10000|0,35 µm|0.195|30|420|w|s|d|unix
MIPS R14000|2001|1|1|MIPS (64 bit)|R10000|130 nm|0.6|17|1400|w|s|d|unix
Sun SPARC MB86900|1986|1|1|SPARC (32 bit)|SPARC V7|1,3 µm|0.0167|3|10|w||d|solaris
Sun SuperSPARC|1992|1|1|SPARC (32 bit)|SPARC V8|0,8 µm|0.04|14.3|87|w|s|d|solaris
Sun UltraSPARC|1995|1|1|SPARC (64 bit)|SPARC V9|0,47 µm|0.167|28|330|w|s|d|solaris
Sun UltraSPARC II|1997|1|1|SPARC (64 bit)|SPARC V9|0,35 µm|0.3|25|600|w|s|d|solaris
Sun UltraSPARC III|2001|1|1|SPARC (64 bit)|Cheetah|180 nm|0.75|60|1800|s|w|s|solaris
Sun UltraSPARC T1|2005|8|32|SPARC (64 bit)|Niagara|90 nm|1.2|72|18000|s||s|solaris
Sun UltraSPARC T2|2007|8|64|SPARC (64 bit)|Niagara 2|65 nm|1.4|95|32000|s||s|solaris
HP PA-7100|1992|1|1|PA-RISC (32 bit)|PA-RISC 1.1|0,8 µm|0.1|23|125|w|s|d|hpux
HP PA-8000|1996|1|1|PA-RISC (64 bit)|PA-RISC 2.0|0,5 µm|0.18|40|450|s|w|s|hpux
HP PA-8700|2001|1|1|PA-RISC (64 bit)|PA-RISC 2.0|180 nm|0.75|7.1|2000|s|w|s|hpux
HP PA-8800|2004|2|2|PA-RISC (64 bit)|PA-RISC 2.0|130 nm|1|55|6000|s||s|hpux
Acorn ARM1|1985|1|1|ARM (32 bit)|ARMv1|3 µm|0.006|0.1|3|w||d|riscos
Acorn ARM2|1987|1|1|ARM (32 bit)|ARMv2|2 µm|0.008|0.25|4|u||d|riscos
Acorn ARM3|1989|1|1|ARM (32 bit)|ARMv2a|1,5 µm|0.025|1|13|u||d|riscos
ARM610|1993|1|1|ARM (32 bit)|ARMv3|0,8 µm|0.033|0.5|28|t|u|m|tascabile
ARM7TDMI|1994|1|1|ARM (32 bit)|ARMv4T|0,35 µm|0.0168|0.05|15|e|g|e|nessuno
DEC StrongARM SA-110|1996|1|1|ARM (32 bit)|StrongARM|0,35 µm|0.2|0.9|230|t|u|m|tascabile
Samsung S5L8900 (primo iPhone)|2007|1|1|ARMv6 (32 bit)|ARM11|90 nm|0.412|0.6|500|t||m|iosantico
Apple APL0298 (iPhone 3GS)|2009|1|1|ARMv7 (32 bit)|Cortex-A8|65 nm|0.6|0.8|1200|t||m|iosantico
"""

# nome | anno | core | dettaglio core | thread | isa | micro | nm | base | turbo | W | potenza (M=misurata, altrimenti stima) | tipo | tipo2 | formato | so
SPECIALI = """
Apple A4|2010|1||1|ARMv7 (32 bit)|Cortex-A8|45 nm|1||1.5|90|t||m|iosantico
Apple A5|2011|2||2|ARMv7 (32 bit)|Cortex-A9|45 nm|1||2|260|t||m|iosantico
Apple A5X|2012|2||2|ARMv7 (32 bit)|Cortex-A9|45 nm|1||3|270|t||m|iosantico
Apple A6|2012|2||2|ARMv7 (32 bit)|Swift|32 nm|1.3||2|560|t||m|iosantico
Apple A6X|2012|2||2|ARMv7 (32 bit)|Swift|32 nm|1.4||3|610|t||m|iosantico
Apple A7|2013|2||2|ARMv8 (64 bit)|Cyclone|28 nm|1.4||2.5|1150|t||m|ios12
Apple A10 Fusion|2016|4|2P+2E|4|ARMv8 (64 bit)|Hurricane + Zephyr|16 nm|2.34||4|2900|t||m|ios15
Apple A10X Fusion|2017|6|3P+3E|6|ARMv8 (64 bit)|Hurricane + Zephyr|10 nm|2.38||6|4900|t||m|ios17
Apple S9|2023|2||2|ARMv8 (64 bit)|Sawtooth|4 nm|1.8||1|1500|t||m|watchos
AWS Graviton|2018|16||16|ARMv8 (64 bit)|Cortex-A72|16 nm|2.3||95|5400|s||s|srvarm
AWS Graviton2|2020|64||64|ARMv8 (64 bit)|Neoverse N1|7 nm|2.5||110|M28040|s||s|srvarm
AWS Graviton3|2022|64||64|ARMv8 (64 bit)|Neoverse V1|5 nm|2.6||100|40000|s||s|srvarm
AWS Graviton4|2024|96||96|ARMv9 (64 bit)|Neoverse V2|4 nm|2.8||200|M56557|s||s|srvarm
AWS Graviton5|2025|192||192|ARMv9 (64 bit)|Neoverse V3|3 nm|||350|115000|s||s|srvarm
Microsoft Azure Cobalt 100|2024|128||128|ARMv9 (64 bit)|Neoverse N2|5 nm|3.4||250|72000|s||s|srvarm
Alibaba Yitian 710|2021|128||128|ARMv9 (64 bit)|Neoverse N2|5 nm|3.2||250|62000|s||s|srvarm
NVIDIA Grace|2023|72||72|ARMv9 (64 bit)|Neoverse V2|4 nm|3.1|3.5|250|M57300|s||s|srvarm
NVIDIA Vera|2026|88||176|ARMv9 (64 bit)|Olympus|3 nm|||350|105000|s||s|srvarm
Fujitsu A64FX|2020|48||48|ARMv8 (64 bit)|A64FX|7 nm|2.2||170|21000|s||s|srvarm
Marvell ThunderX2 CN9980|2018|32||128|ARMv8 (64 bit)|Vulcan|16 nm|2.2|2.5|180|15500|s||s|srvarm
Cavium ThunderX CN8890|2014|48||48|ARMv8 (64 bit)|ThunderX|28 nm|2||120|6500|s||s|srvarm
Qualcomm Centriq 2460|2017|48||48|ARMv8 (64 bit)|Falkor|10 nm|2.2|2.6|120|17500|s||s|srvarm
HiSilicon Kunpeng 920 (64 core)|2019|64||64|ARMv8 (64 bit)|TaiShan v110|7 nm|2.6||180|24000|s||s|srvcina
Ampere eMAG 8180|2018|32||32|ARMv8 (64 bit)|Skylark|16 nm|3|3.3|125|M8684|s||s|srvarm
NVIDIA RTX Spark N1X (20 core)|2026|20|10P+10E|20|ARMv9 (64 bit)|Cortex-X925 + Cortex-A725|3 nm|||80|M41617|w|g|p|woanvidia
NVIDIA RTX Spark N1X (18 core)|2026|18||18|ARMv9 (64 bit)|Cortex-X925 + Cortex-A725|3 nm|||80|M36025|w|g|p|woanvidia
Xiaomi XRING O1|2025|10|2P+8E|10|ARMv9 (64 bit)|Cortex-X925 + A725 + A520|3 nm|3.9||12|M15765|t||m|android
CIX P1 CD8180|2025|12|8P+4E|12|ARMv9 (64 bit)|Cortex-A720 + A520|6 nm|2.6||28|M9600|e|u|e|armbian
Broadcom BCM2835 (Raspberry Pi 1 e Zero)|2012|1||1|ARMv6 (32 bit)|ARM11|40 nm|0.7|1|2|30|e||e|rpi32
Broadcom BCM2836 (Raspberry Pi 2)|2015|4||4|ARMv7 (32 bit)|Cortex-A7|40 nm|0.9||3|M233|e||e|rpi32
Broadcom BCM2837 (Raspberry Pi 3)|2016|4||4|ARMv8 (64 bit)|Cortex-A53|40 nm|1.2||4|M268|e||e|rpi
Broadcom BCM2837B0 (Raspberry Pi 3 B+)|2018|4||4|ARMv8 (64 bit)|Cortex-A53|40 nm|1.4||5|M300|e||e|rpi
Broadcom RP3A0 (Raspberry Pi Zero 2 W)|2021|4||4|ARMv8 (64 bit)|Cortex-A53|40 nm|1||2.5|M198|e||e|rpi
Broadcom BCM2711 (Raspberry Pi 4)|2019|4||4|ARMv8 (64 bit)|Cortex-A72|28 nm|1.5|1.8|6|M668|e||e|rpi
Broadcom BCM2712 (Raspberry Pi 5)|2023|4||4|ARMv8 (64 bit)|Cortex-A76|16 nm|2.4||10|M2179|e||e|rpi
Phytium FT-1500A/4|2015|4||4|ARMv8 (64 bit)|FTC660|28 nm|2||15|M1579|u||d|cina
Phytium FT-2000/4|2019|4||4|ARMv8 (64 bit)|FTC663|16 nm|2.2|2.6|10|M1658|u||d|cina
Phytium D2000/8|2020|8||8|ARMv8 (64 bit)|FTC663|14 nm|2.3||25|M2600|u||d|cina
Phytium D3000|2023|8||8|ARMv8 (64 bit)|FTC862|14 nm|2.5||35|M5560|u||d|cina
Phytium FT-2000+/64|2017|64||64|ARMv8 (64 bit)|FTC662|16 nm|2.2||100|M9605|s||s|srvcina
Loongson 3A4000|2019|4||4|MIPS (64 bit)|GS464V|28 nm|1.8||40|1700|u||d|loong
Loongson 3A5000|2021|4||4|LoongArch (64 bit)|LA464|12 nm|2.5||35|3300|u||d|loong
Loongson 3A6000|2023|4||8|LoongArch (64 bit)|LA664|12 nm|2.5||50|6000|u||d|loong
Loongson 3C5000|2022|16||16|LoongArch (64 bit)|LA464|12 nm|2.2||150|11000|s||s|loong
Loongson 3C6000|2025|16||32|LoongArch (64 bit)|LA664|12 nm|2.2||120|21000|s||s|loong
Sunway SW26010|2016|260||260|Sunway (64 bit)|SW26010|28 nm|1.45||300|30000|s||s|raiseos
MCST Elbrus-8S|2016|8||8|Elbrus (64 bit)|Elbrus v4|28 nm|1.3||80|4200|s|u|s|elbrus
Baikal-M|2020|8||8|ARMv8 (64 bit)|Cortex-A57|28 nm|1.5||35|2300|u||d|debianarm
IBM POWER7|2010|8||32|PowerPC (64 bit)|POWER7|45 nm|3.8|4.1|200|12500|s||s|aix
IBM POWER8|2014|12||96|PowerPC (64 bit)|POWER8|22 nm|3.5|4|190|24000|s||s|aix
IBM POWER9|2017|22||88|PowerPC (64 bit)|POWER9|14 nm|2.8|3.8|190|33000|s||s|aix
IBM Power10|2021|15||120|PowerPC (64 bit)|Power10|7 nm|3.5|4|250|52000|s||s|aix
IBM Power11|2025|16||128|PowerPC (64 bit)|Power11|7 nm|3.8|4.4|280|66000|s||s|aix
IBM z15|2019|12||24|z/Architecture (64 bit)|z15|14 nm|5.2||200|32000|s||s|zos
IBM Telum (z16)|2022|8||16|z/Architecture (64 bit)|Telum|7 nm|5.2||200|30000|s||s|zos
IBM Telum II (z17)|2025|8||16|z/Architecture (64 bit)|Telum II|5 nm|5.5||200|35000|s||s|zos
Oracle SPARC T5|2013|16||128|SPARC (64 bit)|SPARC S3|28 nm|3.6||200|15000|s||s|solaris
Oracle SPARC M7|2015|32||256|SPARC (64 bit)|SPARC S4|20 nm|4.13||300|40000|s||s|solaris
Oracle SPARC M8|2017|32||256|SPARC (64 bit)|SPARC S5|20 nm|5||300|50000|s||s|solaris
Fujitsu SPARC64 VIIIfx|2011|8||8|SPARC (64 bit)|SPARC64|45 nm|2||58|4200|s||s|solaris
IBM Cell (PlayStation 3)|2006|8|1P+7E|2|PowerPC (64 bit)|Cell BE|90 nm|3.2||80|1100|g||c|console
IBM Xenon (Xbox 360)|2005|3||6|PowerPC (64 bit)|Xenon|90 nm|3.2||80|900|g||c|console
IBM Espresso (Wii U)|2012|3||3|PowerPC (32 bit)|PowerPC 750|45 nm|1.24||10|420|g||c|console
AMD Jaguar (PlayStation 4)|2013|8||8|x86-64|Jaguar|28 nm|1.6||35|2500|g||c|console
AMD Jaguar (PlayStation 4 Pro)|2016|8||8|x86-64|Jaguar|16 nm|2.13||35|3300|g||c|console
AMD Jaguar (Xbox One)|2013|8||8|x86-64|Jaguar|28 nm|1.75||35|2750|g||c|console
AMD Jaguar (Xbox One X)|2017|8||8|x86-64|Jaguar|16 nm|2.3||40|3700|g||c|console
AMD Zen 2 (PlayStation 5)|2020|8||16|x86-64|Zen 2|7 nm|3.5||60|16500|g||c|console
AMD Zen 2 (PlayStation 5 Pro)|2024|8||16|x86-64|Zen 2|4 nm|3.85||60|17800|g||c|console
AMD Zen 2 (Xbox Series X)|2020|8||16|x86-64|Zen 2|7 nm|3.8||65|17900|g||c|console
AMD Zen 2 (Xbox Series S)|2020|8||16|x86-64|Zen 2|7 nm|3.6||45|17000|g||c|console
NVIDIA T239 (Nintendo Switch 2)|2025|8||8|ARMv8 (64 bit)|Cortex-A78C|8 nm|1|1.7|10|5200|g||h|console
SiFive FU740|2021|4||4|RISC-V (64 bit)|U74|28 nm|1.2||8|200|e||e|riscv
StarFive JH7110|2022|4||4|RISC-V (64 bit)|SiFive U74|28 nm|1.5||5|260|e||e|riscv
T-Head TH1520|2023|4||4|RISC-V (64 bit)|XuanTie C910|12 nm|1.85||10|450|e||e|riscv
SpacemiT K1|2024|8||8|RISC-V (64 bit)|SpacemiT X60|22 nm|1.6||5|600|e||e|riscv
ESWIN EIC7700X|2024|4||4|RISC-V (64 bit)|SiFive P550|12 nm|1.4|1.8|10|700|e||e|riscv
Sophgo SG2042|2023|64||64|RISC-V (64 bit)|XuanTie C920|12 nm|2||120|6500|s|w|s|riscv
Allwinner D1|2021|1||1|RISC-V (64 bit)|XuanTie C906|22 nm|1||2|40|e||e|riscv
Espressif ESP32|2016|2||2|Xtensa (32 bit)|Xtensa LX6|40 nm|0.24||0.5|15|e||e|mcu
Espressif ESP8266|2014|1||1|Xtensa (32 bit)|Xtensa L106|40 nm|0.08|0.16|0.3|3|e||e|mcu
Espressif ESP32-S3|2021|2||2|Xtensa (32 bit)|Xtensa LX7|40 nm|0.24||0.5|18|e||e|mcu
Espressif ESP32-C3|2021|1||1|RISC-V (32 bit)|RV32IMC|40 nm|0.16||0.3|8|e||e|mcu
Raspberry Pi RP2040|2021|2||2|ARMv6-M (32 bit)|Cortex-M0+|40 nm|0.133||0.1|7|e||e|mcu
Raspberry Pi RP2350|2024|2||2|ARMv8-M (32 bit)|Cortex-M33 e Hazard3|40 nm|0.15||0.1|13|e||e|mcu
Microchip ATmega328P (Arduino Uno)|2009|1||1|8 bit|AVR|0,35 µm|0.016|0.02|0.05|0.5|e||e|mcu
STMicroelectronics STM32F103|2007|1||1|ARMv7-M (32 bit)|Cortex-M3|180 nm|0.072||0.1|4|e||e|mcu
AMD Custom APU 0405 (Steam Deck)|2022|4||8|x86-64|Zen 2 (Van Gogh)|7 nm|2.4|3.5|15|8900|g||h|steamos
Intel Itanium 2 9050|2006|2||4|IA-64 (64 bit)|Montecito|90 nm|1.6||104|900|s||s|itanium
Intel Itanium 9150M|2007|2||4|IA-64 (64 bit)|Montvale|90 nm|1.66||104|950|s||s|itanium
Intel Itanium 9350|2010|4||8|IA-64 (64 bit)|Tukwila|65 nm|1.73||185|2600|s||s|itanium
Intel Itanium 9560|2012|8||16|IA-64 (64 bit)|Poulson|32 nm|2.53||170|7500|s||s|itanium
Intel Itanium 9760|2017|8||16|IA-64 (64 bit)|Kittson|32 nm|2.66||170|8000|s||s|itanium
Intel Quark SoC X1000|2013|1||1|x86 (32 bit)|Quark (Clanton)|32 nm|0.4||2.2|25|e||e|embarm
Centaur CNS (CHA)|2020|8||8|x86-64|CNS|16 nm|2.5||60|M8014|s||s|linux64
"""

# chiave nel benchmark -> scheda. nome | anno | core | dettaglio | isa | micro | nm | GHz | W | tipo | tipo2 | formato | so
APPLE = """
A8|Apple A8|2014|2||8|Typhoon|20 nm|1.4|2.5*|t||m|ios12
A8X|Apple A8X|2014|3||8|Typhoon|20 nm|1.5|4*|t||m|ios15
A9|Apple A9|2015|2||8|Twister|14 nm|1.85|3.5*|t||m|ios15
A9X|Apple A9X|2015|2||8|Twister|16 nm|2.26|5*|t||m|ios16
A11 BIONIC|Apple A11 Bionic|2017|6|2P+4E|8|Monsoon + Mistral|10 nm|2.39|5*|t||m|ios16
A12 BIONIC|Apple A12 Bionic|2018|6|2P+4E|8|Vortex + Tempest|7 nm|2.49|5*|t||m|ios18
A12X BIONIC|Apple A12X Bionic|2018|8|4P+4E|8|Vortex + Tempest|7 nm|2.49|10*|t||m|ipados27
A12Z BIONIC|Apple A12Z Bionic|2020|8|4P+4E|8|Vortex + Tempest|7 nm|2.49|10*|t||m|ipados27
A13 BIONIC|Apple A13 Bionic|2019|6|2P+4E|8|Lightning + Thunder|7 nm|2.65|6*|t||m|ios27
A14 BIONIC|Apple A14 Bionic|2020|6|2P+4E|8|Firestorm + Icestorm|5 nm|3.1|6*|t||m|ios27
A15 BIONIC|Apple A15 Bionic|2021|6|2P+4E|8|Avalanche + Blizzard|5 nm|3.23|7*|t||m|ios27
A16|Apple A16 (iPad)|2025|5|2P+3E|8|Everest + Sawtooth|4 nm|3.46|7*|t||m|ios27
A16 BIONIC|Apple A16 Bionic|2022|6|2P+4E|8|Everest + Sawtooth|4 nm|3.46|7*|t||m|ios27
A17 PRO|Apple A17 Pro|2023|6|2P+4E|8|Everest + Sawtooth|3 nm|3.78|8*|t||m|ios27
A18|Apple A18|2024|6|2P+4E|9|Everest + Sawtooth|3 nm|4.04|8*|t||m|ios27
A18 PRO|Apple A18 Pro|2024|6|2P+4E|9|Everest + Sawtooth|3 nm|4.04|8*|t||m|ios27
A18 PRO (MACBOOK NEO)|Apple A18 Pro (MacBook Neo)|2026|6|2P+4E|9|Everest + Sawtooth|3 nm|4.04|8*|u||p|macos
A19|Apple A19|2025|6|2P+4E|9|A19|3 nm|4.26|8*|t||m|ios27
A19 PRO|Apple A19 Pro|2025|6|2P+4E|9|A19|3 nm|4.26|10*|t||m|ios27
M1 8|Apple M1|2020|8|4P+4E|8|Firestorm + Icestorm|5 nm|3.2|15.1|u|w|p|macosasahi
M1 PRO 8|Apple M1 Pro (8 core)|2021|8|6P+2E|8|Firestorm + Icestorm|5 nm|3.23|30*|w|u|p|macosasahi
M1 PRO 10|Apple M1 Pro (10 core)|2021|10|8P+2E|8|Firestorm + Icestorm|5 nm|3.23|38*|w|u|p|macosasahi
M1 MAX 10|Apple M1 Max|2021|10|8P+2E|8|Firestorm + Icestorm|5 nm|3.23|40*|w||p|macosasahi
M1 ULTRA 20|Apple M1 Ultra|2022|20|16P+4E|8|Firestorm + Icestorm|5 nm|3.23|60|w||d|macosasahi
M2 8|Apple M2|2022|8|4P+4E|8|Avalanche + Blizzard|5 nm|3.5|20*|u|w|p|macosasahi
M2 PRO 10|Apple M2 Pro (10 core)|2023|10|6P+4E|8|Avalanche + Blizzard|5 nm|3.5|32*|w|u|p|macosasahi
M2 PRO 12|Apple M2 Pro (12 core)|2023|12|8P+4E|8|Avalanche + Blizzard|5 nm|3.5|38*|w|u|p|macosasahi
M2 MAX 12|Apple M2 Max|2023|12|8P+4E|8|Avalanche + Blizzard|5 nm|3.68|40*|w||p|macosasahi
M2 ULTRA 24|Apple M2 Ultra|2023|24|16P+8E|8|Avalanche + Blizzard|5 nm|3.7|75*|w||d|macosasahi
M3 8|Apple M3|2023|8|4P+4E|8|Everest + Sawtooth|3 nm|4.05|20|u|w|p|macosm3
M3 PRO 11|Apple M3 Pro (11 core)|2023|11|5P+6E|8|Everest + Sawtooth|3 nm|4.05|27|w|u|p|macosm3
M3 PRO 12|Apple M3 Pro (12 core)|2023|12|6P+6E|8|Everest + Sawtooth|3 nm|4.05|27|w|u|p|macosm3
M3 MAX 14|Apple M3 Max (14 core)|2023|14|10P+4E|8|Everest + Sawtooth|3 nm|4.05|78|w||p|macosm3
M3 MAX 16|Apple M3 Max (16 core)|2023|16|12P+4E|8|Everest + Sawtooth|3 nm|4.05|78|w||p|macosm3
M3 ULTRA 28|Apple M3 Ultra (28 core)|2025|28|20P+8E|8|Everest + Sawtooth|3 nm|4.05|140*|w||d|macos
M3 ULTRA 32|Apple M3 Ultra (32 core)|2025|32|24P+8E|8|Everest + Sawtooth|3 nm|4.05|150*|w||d|macos
M4 8|Apple M4 (8 core)|2024|8|4P+4E|9|M4|3 nm|4.4|22|u|w|d|macos
M4 9|Apple M4 (9 core)|2024|9|3P+6E|9|M4|3 nm|4.4|22|u|t|m|ios27
M4 10|Apple M4 (10 core)|2024|10|4P+6E|9|M4|3 nm|4.4|22|u|w|p|macos
M4 PRO 12|Apple M4 Pro (12 core)|2024|12|8P+4E|9|M4|3 nm|4.5|45*|w|u|p|macos
M4 PRO 14|Apple M4 Pro (14 core)|2024|14|10P+4E|9|M4|3 nm|4.5|52*|w|u|p|macos
M4 MAX 14|Apple M4 Max (14 core)|2024|14|10P+4E|9|M4|3 nm|4.5|60*|w||p|macos
M4 MAX 16|Apple M4 Max (16 core)|2024|16|12P+4E|9|M4|3 nm|4.5|70*|w||p|macos
M5 10|Apple M5|2025|10|4P+6E|9|M5|3 nm|4.6|28|u|w|p|macos
M5 PRO 15|Apple M5 Pro (15 core)|2026|15||9|M5|3 nm|4.6|55*|w|u|p|macos
M5 PRO 18|Apple M5 Pro (18 core)|2026|18||9|M5|3 nm|4.6|65*|w|u|p|macos
M5 MAX 18|Apple M5 Max|2026|18||9|M5|3 nm|4.6|75*|w||p|macos
M5 ULTRA 30|Apple M5 Ultra (30 core)|2026|30||9|M5|3 nm||140*|w||d|macos
M5 ULTRA 36|Apple M5 Ultra (36 core)|2026|36|12P+24E|9|M5|3 nm||160*|w||d|macos
M6 12|Apple M6|2026|12|2P+10E|9|M6|2 nm||28*|u|w|p|macos
"""

# sottostringa del nome nel benchmark (maiuscolo) | nome | anno | core | dettaglio | isa | micro | nm | GHz | W | tipo | tipo2 | formato | so | altri nomi
VARI = """
X1E-78-100,X1E78100|Qualcomm Snapdragon X Elite X1E-78-100|2024|12|12P|8|Oryon|4 nm|3.4|23|u|w|p|woa
X1E-80-100,X1E80100|Qualcomm Snapdragon X Elite X1E-80-100|2024|12|12P|8|Oryon|4 nm|3.4|28*|u|w|p|woa
X1E-84-100,X1E84100|Qualcomm Snapdragon X Elite X1E-84-100|2024|12|12P|8|Oryon|4 nm|3.8|45*|u|w|p|woa
X1E001DE|Qualcomm Snapdragon X Elite X1E-00-1DE|2024|12|12P|8|Oryon|4 nm|3.8|60*|u|w|d|woa
X1P-64-100|Qualcomm Snapdragon X Plus X1P-64-100|2024|10|10P|8|Oryon|4 nm|3.4|23*|u||p|woa
X1P42100,X PLUS (8-CORE)|Qualcomm Snapdragon X Plus X1P-42-100|2024|8|8P|8|Oryon|4 nm|3.4|30|u||p|woa
X126100|Qualcomm Snapdragon X X1-26-100|2025|8|8P|8|Oryon|4 nm|3|30|u||p|woa
X2E80100,X2 ELITE @|Qualcomm Snapdragon X2 Elite X2E-80-100|2026|12|6P+6E|8|Oryon (terza generazione)|3 nm|4|30*|u|w|p|woa
X2E84100|Qualcomm Snapdragon X2 Elite X2E-84-100|2026|12|6P+6E|8|Oryon (terza generazione)|3 nm|4|35*|u|w|p|woa
X2E88100|Qualcomm Snapdragon X2 Elite X2E-88-100|2026|18|12P+6E|8|Oryon (terza generazione)|3 nm|4|40*|u|w|p|woa
X2E90100|Qualcomm Snapdragon X2 Elite X2E-90-100|2026|18|12P+6E|8|Oryon (terza generazione)|3 nm|4|40*|u|w|p|woa
X2E94100|Qualcomm Snapdragon X2 Elite Extreme X2E-94-100|2026|18|12P+6E|8|Oryon (terza generazione)|3 nm|4.4|50*|w|u|p|woa
X2P42100,X2 PLUS (6-CORE)|Qualcomm Snapdragon X2 Plus X2P-42-100|2026|6|6P|8|Oryon (terza generazione)|3 nm|4|20*|u||p|woa
X2P64100,X2 PLUS @|Qualcomm Snapdragon X2 Plus X2P-64-100|2026|10|6P+4E|8|Oryon (terza generazione)|3 nm|4|25*|u||p|woa
C1-10-100,C110100|Qualcomm Snapdragon C C1-10-100|2026|8||8|Kryo|4 nm||10*|u||p|woa
IQX7181|Qualcomm Dragonwing IQ-X7181|2025|12|12P|8|Oryon|4 nm|3.4|45*|e|u|e|woa
SNAPDRAGON 7C GEN 2|Qualcomm Snapdragon 7c Gen 2|2021|8|2P+6E|8|Kryo 468 (2x A76 + 6x A55)|8 nm|2.55|7|u||p|woa
SNAPDRAGON 7CPLUS GEN 3|Qualcomm Snapdragon 7c+ Gen 3|2021|8|4P+4E|8|Kryo (4x A78 + 4x A55)|6 nm|2.4|7*|u||p|woa
SNAPDRAGON 7C @|Qualcomm Snapdragon 7c|2020|8|2P+6E|8|Kryo 468 (2x A76 + 6x A55)|8 nm|2.4|9|u||p|woa
SNAPDRAGON 8CX GEN 3|Qualcomm Snapdragon 8cx Gen 3|2021|8|4P+4E|8|Cortex-X1 + Cortex-A78|5 nm|3|15*|u||p|woa
SNAPDRAGON 8CX GEN 2|Qualcomm Snapdragon 8cx Gen 2|2020|8|4P+4E|8|Kryo 495 (4x A76 + 4x A55)|7 nm|3.15|7|u||p|woa
SNAPDRAGON 8CX @|Qualcomm Snapdragon 8cx|2019|8|4P+4E|8|Kryo 495 (4x A76 + 4x A55)|7 nm|2.84|7|u||p|woa
SNAPDRAGON 8C @|Qualcomm Snapdragon 8c|2019|8|4P+4E|8|Kryo 490 (4x A76 + 4x A55)|7 nm|2.46|7*|u||p|woa
SNAPDRAGON 850|Qualcomm Snapdragon 850|2018|8|4P+4E|8|Kryo 385 (4x A75 + 4x A55)|10 nm|2.96|5|u||p|woa
MICROSOFT ARM SQ1|Microsoft SQ1|2019|8|4P+4E|8|Kryo 495 (4x A76 + 4x A55)|7 nm|3|7|u||p|woa
MICROSOFT SQ2|Microsoft SQ2|2020|8|4P+4E|8|Kryo 495 (4x A76 + 4x A55)|7 nm|3.15|7|u||p|woa
MICROSOFT SQ3|Microsoft SQ3|2022|8|4P+4E|8|Cortex-X1 + Cortex-A78|5 nm|3|15*|u||p|woa
AMPERE-1A 192|Ampere AmpereOne A192-26X|2024|192||8|AmpereOne|5 nm|2.6|276*|s||s|srvarm
192 CORE 3200|Ampere AmpereOne A192-32X|2024|192||8|AmpereOne|5 nm|3.2|400*|s||s|srvarm
HYGON C86 3185|Hygon C86 3185|2018|8||X|Dhyana (Zen)|14 nm|3.2|95*|u||d|cina
HYGON C86 3250|Hygon C86 3250|2020|8||X|Dhyana (Zen)|14 nm|2.8|75*|u||d|cina
HYGON C86 3330|Hygon C86 3330|2022|4||X|C86-3G (Zen)|14 nm|3|65*|u||d|cina
HYGON C86 3350 ,OPN:3350)|Hygon C86 3350|2022|8||X|C86-3G (Zen)|14 nm|3|70*|u||d|cina
HYGON C86 3350E|Hygon C86 3350E|2022|8||X|C86-3G (Zen)|14 nm|3|65*|u||d|cina
3350M|Hygon C86 3350M|2023|8||X|C86-3G (Zen)|14 nm|2.4|35*|u||p|cina
HYGON C86 7255|Hygon C86 7255|2020|16||X|Dhyana (Zen)|14 nm|2.2|120*|s||s|srvcina
3430E|Hygon C86-4G 3430E|2025|4||X|C86-4G|7 nm||55*|u||d|cina
OPN:3450)|Hygon C86-4G 3450|2024|8||X|C86-4G|7 nm|3.4|85*|u||d|cina
3450E|Hygon C86-4G 3450E|2025|8||X|C86-4G|7 nm||75*|u||d|cina
3450M|Hygon C86-4G 3450M|2025|8||X|C86-4G|7 nm||35*|u||p|cina
OPN:3490|Hygon C86-4G 3490|2025|16||X|C86-4G|7 nm||105*|w|u|d|cina
OPN:5440|Hygon C86-4G 5440|2024|16||X|C86-4G|7 nm||120*|s||s|srvcina
OPN:7490|Hygon C86-4G 7490|2024|64||X|C86-4G|7 nm||280*|s||s|srvcina
KX-6640A|Zhaoxin KaiXian KX-6640A|2019|4||X|LuJiaZui|16 nm|2.6|25*|u||d|cina
KX-6640MA|Zhaoxin KaiXian KX-6640MA|2020|4||X|LuJiaZui|16 nm|2.1|18*|u||p|cina
KX-7000|Zhaoxin KaiXian KX-7000|2023|8||X|Century Avenue|7 nm|3.6|65*|u||d|cina
KX-U6580|Zhaoxin KaiXian KX-U6580|2019|8||X|LuJiaZui|16 nm|2.5|70|u||d|cina
KX-U6780A|Zhaoxin KaiXian KX-U6780A|2019|8||X|LuJiaZui|16 nm|2.7|70|u||d|cina
C4700@|Zhaoxin KaiXian ZX-C+ C4700|2016|4||X|ZhangJiang|28 nm|2|18*|u||d|cina
C4701@|Zhaoxin KaiXian ZX-C+ C4701|2016|4||X|ZhangJiang|28 nm|2|18*|u||d|cina
D4600@|Zhaoxin KaiXian ZX-D D4600|2017|4||X|WuDaoKou|28 nm|2|25*|u||d|cina
Z3-6540M|Zhaoxin ZhaoXin Z3-6540M|2021|4||X|LuJiaZui|16 nm|2.1|18*|u||p|cina
VIA SAMUEL 2|VIA C3 Samuel 2|2001|1||Y|C5B|150 nm|0.8|12*|u||d|x86vecchio
VIA C3 EZRA|VIA C3 Ezra|2001|1||Y|C5C|130 nm|0.8|9*|u||d|x86vecchio
VIA NEHEMIAH|VIA C3 Nehemiah|2003|1||Y|C5XL|130 nm|1.2|15*|u||d|x86vecchio
VIA C7 1500|VIA C7 1500|2005|1||Y|Esther|90 nm|1.5|12*|u||d|x86vecchio
VIA C7-D 1500|VIA C7-D 1500|2006|1||Y|Esther|90 nm|1.5|20*|u||d|x86vecchio
VIA C7-D 1800|VIA C7-D 1800|2006|1||Y|Esther|90 nm|1.8|20*|u||d|x86vecchio
VIA C7-D 2000|VIA C7-D 2000|2006|1||Y|Esther|90 nm|2|20*|u||d|x86vecchio
VIA C7-M 1000|VIA C7-M 1000|2006|1||Y|Esther|90 nm|1|5*|u||p|x86vecchio
VIA C7-M 1200|VIA C7-M 1200|2006|1||Y|Esther|90 nm|1.2|7*|u||p|x86vecchio
VIA C7-M 1600|VIA C7-M 1600|2006|1||Y|Esther|90 nm|1.6|8*|u||p|x86vecchio
VIA EDEN 800|VIA Eden 800|2006|1||Y|Esther|90 nm|0.8|3*|e||e|x86vecchio
VIA EDEN 1000|VIA Eden 1000|2006|1||Y|Esther|90 nm|1|5*|e||e|x86vecchio
VIA EDEN 1200|VIA Eden 1200|2006|1||Y|Esther|90 nm|1.2|7*|e||e|x86vecchio
VIA EDEN X2 U4200|VIA Eden X2 U4200|2011|2||X|Isaiah|40 nm|1|10*|e||e|linux64
VIA EDEN X4 C4250|VIA Eden X4 C4250|2013|4||X|Isaiah II|28 nm|1.2|15*|e||e|linux64
VIA NANO L1900|VIA Nano L1900|2009|1||X|Isaiah|65 nm|1.4|17*|u||d|linux64
VIA NANO L2007|VIA Nano L2007|2009|1||X|Isaiah|65 nm|1.6|17*|u||p|linux64
VIA NANO L2100|VIA Nano L2100|2008|1||X|Isaiah|65 nm|1.8|25|u||d|linux64
VIA NANO L2207|VIA Nano L2207|2009|1||X|Isaiah|65 nm|1.6|17*|u||p|linux64
VIA NANO L3025|VIA Nano L3025|2009|1||X|Isaiah|65 nm|1.6|17*|u||p|linux64
VIA NANO L3050|VIA Nano L3050|2009|1||X|Isaiah|65 nm|1.8|20*|u||p|linux64
VIA NANO L3600|VIA Nano L3600|2010|1||X|Isaiah|65 nm|2|25*|u||d|linux64
VIA NANO U2250|VIA Nano U2250|2008|1||X|Isaiah|65 nm|1.3|8|u||p|linux64
VIA NANO U2500|VIA Nano U2500|2008|1||X|Isaiah|65 nm|1.2|6.8|u||p|linux64
VIA NANO U3100|VIA Nano U3100|2009|1||X|Isaiah|65 nm|1.3|6*|u||p|linux64
VIA NANO U3300|VIA Nano U3300|2009|1||X|Isaiah|65 nm|1.2|5*|u||p|linux64
VIA NANO U3500|VIA Nano U3500|2009|1||X|Isaiah|65 nm|1|5*|u||p|linux64
VIA NANO X2 L4350|VIA Nano X2 L4350|2011|2||X|Isaiah|40 nm|1.6|27*|u||d|linux64
VIA NANO X2 U4025|VIA Nano X2 U4025|2011|2||X|Isaiah|40 nm|1.2|13*|u||p|linux64
C4650@|VIA QuadCore C4650|2015|4||X|Isaiah II|28 nm|2|18*|u||d|linux64
VIA QUADCORE L4700|VIA QuadCore L4700|2011|4||X|Isaiah|40 nm|1.2|27.5*|u||d|linux64
VIA QUADCORE U4650|VIA QuadCore U4650|2011|4||X|Isaiah|40 nm|1|18*|u||p|linux64
JINTIDE C4215R|Montage Jintide C4215R|2020|8||X|Cascade Lake|14 nm|3.2|130*|s||s|srvcina
JINTIDE C5418Y|Montage Jintide C5418Y|2023|24||X|Sapphire Rapids|Intel 7|2|185*|s||s|srvcina
SC9853I|Spreadtrum SC9853i|2017|8||X|Airmont (Intel)|14 nm|1.8|4*|t||m|android
JLQ JR510|JLQ JR510|2021|8||8|Cortex-A55|11 nm|2|4*|t||m|android
PXA1908|Marvell PXA1908|2014|4||8|Cortex-A53|28 nm|1.2|2.5*|t||m|androidvecchio
I.MX93|NXP i.MX 93|2023|2||8|Cortex-A55|16 nm|1.7|2.5*|e||e|embarm
IMX8MM|NXP i.MX 8M Mini|2019|4||8|Cortex-A53|14 nm|1.8|3*|e||e|embarm
IMX8MP|NXP i.MX 8M Plus|2021|4||8|Cortex-A53|14 nm|1.8|4*|e||e|embarm
IMX8MQ|NXP i.MX 8M Quad|2018|4||8|Cortex-A53|28 nm|1.5|5*|e||e|embarm
SYNAPTICS VS640|Synaptics VS640|2021|4||8|Cortex-A55|12 nm|1.9|4*|e||e|androidtv
SYNAPTICS VS680|Synaptics VS680|2020|4||8|Cortex-A73|12 nm|2.1|5*|e||e|androidtv
KOMPANIO 1380|MediaTek Kompanio 1380|2022|8|4P+4E|8|4x Cortex-A78 + 4x A55|6 nm|3|7*|u||p|chromeos
KOMPANIO 540|MediaTek Kompanio 540|2025|8|2P+6E|8|2x Cortex-A78 + 6x A55|6 nm|2.6|5*|u||p|chromeos
MT8166|MediaTek MT8166|2020|4||8|Cortex-A53|12 nm|2|2.5*|t||m|android
MT8175|MediaTek MT8175|2019|4||8|Cortex-A53|12 nm|2|2.5*|e||e|android
MT8365|MediaTek Genio 350|2020|4||8|Cortex-A53|14 nm|2|3*|e||e|embarm
MT8370|MediaTek Genio 510|2023|6|2P+4E|8|2x Cortex-A78 + 4x A55|6 nm|2.2|5*|e||e|embarm
MT8390|MediaTek Genio 700|2023|8|2P+6E|8|2x Cortex-A78 + 6x A55|6 nm|2.2|5*|e||e|embarm
MT8391|MediaTek Genio 720|2025|8|2P+6E|8|2x Cortex-A78 + 6x A55|6 nm|2.6|6*|e||e|embarm
MT8696|MediaTek MT8696|2021|4||8|Cortex-A55|12 nm|1.8|3*|e||e|androidtv
QCM4490,QCS4490|Qualcomm QCM4490|2023|8|2P+6E|8|2x Cortex-A78 + 6x A55|4 nm|2.4|5*|e|t|e|android
QCM6690,QCS6690|Qualcomm QCM6690|2025|8||8|Kryo|4 nm|2.9|6*|e|t|e|android
QCM4325|Qualcomm QCM4325|2022|6||8|Kryo|11 nm||4*|e|t|e|android
SA8155P|Qualcomm SA8155P|2019|8|4P+4E|8|Kryo 485 (4x A76 + 4x A55)|7 nm|2.4|10*|e||e|androidauto
SA8195P|Qualcomm SA8195P|2020|8|4P+4E|8|Kryo 495 (4x A76 + 4x A55)|7 nm|2.8|15*|e||e|androidauto
SA8255P|Qualcomm SA8255P|2023|8||8|Kryo|4 nm||20*|e||e|androidauto
SA6155P|Qualcomm SA6155P|2019|8|2P+6E|8|Kryo 460 (2x A76 + 6x A55)|11 nm||8*|e||e|androidauto
SG4250P|Qualcomm Snapdragon G1 Gen 2|2025|8||8|Kryo|||6*|g|t|h|android
"""

# Dispositivi conosciuti che montano il chip: servono per cercare "iPhone 15 Pro" o "Steam Deck"
DISPOSITIVI = {
    'Apple APL0298 (iPhone 3GS)': 'iPhone 3GS', 'Samsung S5L8900 (primo iPhone)': 'iPhone, iPhone 3G',
    'Apple A4': 'iPhone 4, iPad', 'Apple A5': 'iPhone 4S, iPad 2, iPad mini', 'Apple A5X': 'iPad 3', 'Apple A6': 'iPhone 5, iPhone 5c', 'Apple A6X': 'iPad 4',
    'Apple A7': 'iPhone 5s, iPad Air, iPad mini 2', 'Apple A8': 'iPhone 6, iPhone 6 Plus, iPad mini 4', 'Apple A8X': 'iPad Air 2', 'Apple A9': 'iPhone 6s, iPhone SE, iPad 5',
    'Apple A9X': 'iPad Pro 2015', 'Apple A10 Fusion': 'iPhone 7, iPhone 7 Plus, iPad 6, iPad 7', 'Apple A10X Fusion': 'iPad Pro 2017, Apple TV 4K',
    'Apple A11 Bionic': 'iPhone 8, iPhone 8 Plus, iPhone X', 'Apple A12 Bionic': 'iPhone XS, iPhone XR, iPad 8, iPad mini 5', 'Apple A12X Bionic': 'iPad Pro 2018',
    'Apple A12Z Bionic': 'iPad Pro 2020', 'Apple A13 Bionic': 'iPhone 11, iPhone 11 Pro, iPhone SE 2020, iPad 9', 'Apple A14 Bionic': 'iPhone 12, iPhone 12 Pro, iPad Air 4, iPad 10',
    'Apple A15 Bionic': 'iPhone 13, iPhone 13 Pro, iPhone 14, iPhone SE 2022, iPad mini 6', 'Apple A16 Bionic': 'iPhone 14 Pro, iPhone 15, iPhone 15 Plus', 'Apple A16 (iPad)': 'iPad 11 (2025)',
    'Apple A17 Pro': 'iPhone 15 Pro, iPhone 15 Pro Max, iPad mini 7', 'Apple A18': 'iPhone 16, iPhone 16 Plus, iPhone 16e', 'Apple A18 Pro': 'iPhone 16 Pro, iPhone 16 Pro Max',
    'Apple A19': 'iPhone 17', 'Apple A19 Pro': 'iPhone 17 Pro, iPhone 17 Pro Max, iPhone Air', 'Apple S9': 'Apple Watch Series 9, Apple Watch Ultra 2',
    'Apple M1': 'MacBook Air 2020, MacBook Pro 13, Mac mini 2020, iMac 24, iPad Pro 2021', 'Apple M2': 'MacBook Air 2022, MacBook Pro 13, Mac mini 2023, iPad Pro 2022',
    'Apple M3': 'MacBook Air 2024, MacBook Pro 14, iMac 24', 'Apple M4 (10 core)': 'MacBook Air 2025, MacBook Pro 14, Mac mini 2024, iMac 24, iPad Pro 2024',
    'Apple M1 Ultra': 'Mac Studio 2022', 'Apple M2 Ultra': 'Mac Studio 2023, Mac Pro 2023', 'Apple M5': 'MacBook Pro 14 (2025), iPad Pro 2025',
    'Google Tensor': 'Pixel 6, Pixel 6 Pro, Pixel 6a', 'Google Tensor G2': 'Pixel 7, Pixel 7 Pro, Pixel 7a, Pixel Fold', 'Google Tensor G3': 'Pixel 8, Pixel 8 Pro, Pixel 8a',
    'Google Tensor G4': 'Pixel 9, Pixel 9 Pro, Pixel 9a', 'Google Tensor G5': 'Pixel 10, Pixel 10 Pro', 'Google Tensor G6': 'Pixel 11',
    'Samsung Exynos 3110': 'Galaxy S', 'Samsung Exynos 4210': 'Galaxy S II', 'Samsung Exynos 4412': 'Galaxy S III, Galaxy Note II', 'Samsung Exynos 5410': 'Galaxy S4',
    'Samsung Exynos 7420': 'Galaxy S6, Galaxy S6 edge, Galaxy Note5', 'Samsung Exynos 8890': 'Galaxy S7, Galaxy S7 edge', 'Samsung Exynos 8895': 'Galaxy S8, Galaxy Note8',
    'Samsung Exynos 9810': 'Galaxy S9, Galaxy Note9', 'Samsung Exynos 9820': 'Galaxy S10', 'Samsung Exynos 9825': 'Galaxy Note10', 'Samsung Exynos 990': 'Galaxy S20, Galaxy Note20',
    'Samsung Exynos 2100': 'Galaxy S21', 'Samsung Exynos 2200': 'Galaxy S22', 'Samsung Exynos 2400': 'Galaxy S24',
    'Qualcomm Snapdragon 8 Gen 2': 'Galaxy S23', 'Qualcomm Snapdragon 8 Gen 3': 'Galaxy S24 Ultra', 'Qualcomm Snapdragon 8 Elite': 'Galaxy S25, OnePlus 13, Xiaomi 15',
    'HiSilicon Kirin 9000': 'Huawei Mate 40 Pro', 'HiSilicon Kirin 9000S': 'Huawei Mate 60 Pro', 'HiSilicon Kirin 980': 'Huawei P30 Pro, Huawei Mate 20',
    'NVIDIA Tegra X1': 'Nintendo Switch, NVIDIA Shield TV', 'NVIDIA Tegra 3': 'Nexus 7', 'Qualcomm Snapdragon 800': 'Nexus 5',
    'AMD Ryzen Z1 Extreme': 'ASUS ROG Ally, Lenovo Legion Go', 'AMD Ryzen Z1': 'ASUS ROG Ally', 'AMD Custom APU 0405 (Steam Deck)': 'Steam Deck LCD',
    'AMD Ryzen Z2 A': 'ROG Xbox Ally', 'AMD Ryzen Z2 Go': 'Lenovo Legion Go S', 'AMD Ryzen AI Z2 Extreme': 'ROG Xbox Ally X',
    'Allwinner H3': 'Orange Pi One, NanoPi', 'Rockchip RK3588': 'Orange Pi 5 Plus, Radxa ROCK 5B', 'Rockchip RK3399': 'Pinebook Pro, ROCK Pi 4', 'Amlogic S922X': 'ODROID-N2',
    'Microchip ATmega328P (Arduino Uno)': 'Arduino Uno, Arduino Nano', 'Raspberry Pi RP2040': 'Raspberry Pi Pico', 'Raspberry Pi RP2350': 'Raspberry Pi Pico 2',
    'StarFive JH7110': 'VisionFive 2', 'Motorola 68000': 'Commodore Amiga 500, Atari ST, Sega Mega Drive, primo Macintosh', 'MOS Technology 6502': 'Apple II, Atari 2600, BBC Micro',
    'MOS Technology 6510': 'Commodore 64', 'Zilog Z80': 'computer MSX, TRS-80', 'Zilog Z80A': 'ZX Spectrum, Sega Master System', 'Ricoh 2A03': 'Nintendo NES', 'WDC 65C816': 'Apple IIGS, Super Nintendo',
    'Intel 8088': 'IBM PC 5150', 'Intel 80286': 'IBM PC AT', 'ARM7TDMI': 'Game Boy Advance, iPod', 'Motorola 6809': 'TRS-80 Color Computer, Vectrex',
    'Texas Instruments TMS9900': 'TI-99/4A', 'Intel 8080': 'Altair 8800', 'Acorn ARM2': 'Acorn Archimedes', 'ARM610': 'Apple Newton',
}

# Telefoni, tablet e computer molto diffusi: servono a trovare il chip partendo dal dispositivo.
DISPOSITIVI.update({
    'Qualcomm Snapdragon 801': 'Galaxy S5, OnePlus One, LG G3, Fairphone 2', 'Qualcomm Snapdragon 805': 'Nexus 6, Galaxy Note 4', 'Qualcomm Snapdragon 808': 'Nexus 5X, LG G4',
    'Qualcomm Snapdragon 810': 'Nexus 6P, OnePlus 2, HTC One M9', 'Qualcomm Snapdragon 820': 'OnePlus 3, LG G5', 'Qualcomm Snapdragon 821': 'Pixel, Pixel XL, OnePlus 3T, LG G6',
    'Qualcomm Snapdragon 835': 'Pixel 2, OnePlus 5, Xiaomi Mi 6', 'Qualcomm Snapdragon 845': 'Pixel 3, OnePlus 6, Xiaomi Mi 8, Poco F1', 'Qualcomm Snapdragon 855': 'Pixel 4, OnePlus 7, Xiaomi Mi 9',
    'Qualcomm Snapdragon 855+': 'OnePlus 7T, ROG Phone II', 'Qualcomm Snapdragon 865': 'OnePlus 8, Xiaomi Mi 10, Galaxy S20 FE 5G', 'Qualcomm Snapdragon 870': 'Poco F3',
    'Qualcomm Snapdragon 888': 'Xiaomi Mi 11, OnePlus 9, Galaxy Z Fold3, Galaxy Z Flip3', 'Qualcomm Snapdragon 8 Gen 1': 'Xiaomi 12, OnePlus 10 Pro', 'Qualcomm Snapdragon 8+ Gen 1': 'Galaxy Z Fold4, Galaxy Z Flip4, OnePlus 10T, Nothing Phone (2)',
    'Qualcomm Snapdragon 8 Gen 2': 'Galaxy S23, Galaxy Z Fold5, Xiaomi 13, OnePlus 11', 'Qualcomm Snapdragon 8 Gen 3': 'Galaxy S24 Ultra, Galaxy Z Fold6, Xiaomi 14, OnePlus 12',
    'Qualcomm Snapdragon 8 Elite': 'Galaxy S25, Galaxy Z Fold7, Xiaomi 15, OnePlus 13', 'Qualcomm Snapdragon 8 Elite Gen 5': 'Xiaomi 17, OnePlus 15', 'Qualcomm Snapdragon 8s Gen 3': 'Poco F6',
    'Qualcomm Snapdragon 8s Gen 4': 'Nothing Phone (3), Poco F7', 'Qualcomm Snapdragon 7s Gen 2': 'Redmi Note 13 Pro 5G', 'Qualcomm Snapdragon 7s Gen 3': 'Nothing Phone (3a), Fairphone 6',
    'Qualcomm Snapdragon 778G': 'Galaxy A52s 5G', 'Qualcomm Snapdragon 750G': 'Fairphone 4, Galaxy A52 5G', 'Qualcomm Snapdragon 695': 'Redmi Note 11 Pro 5G', 'Qualcomm Snapdragon 680': 'Redmi Note 11',
    'Qualcomm Snapdragon 665': 'Redmi Note 8', 'Qualcomm Snapdragon 662': 'Galaxy Tab A7', 'Qualcomm Snapdragon 8cx Gen 3': 'ThinkPad X13s',
    'Microsoft SQ1': 'Surface Pro X (2019)', 'Microsoft SQ2': 'Surface Pro X (2020)', 'Microsoft SQ3': 'Surface Pro 9 5G',
    'Samsung Exynos 9610': 'Galaxy A50', 'Samsung Exynos 9611': 'Galaxy A51, Galaxy M31', 'Samsung Exynos 1280': 'Galaxy A53, Galaxy A33', 'Samsung Exynos 1380': 'Galaxy A54', 'Samsung Exynos 1480': 'Galaxy A55',
    'Samsung Exynos 1580': 'Galaxy A56', 'Samsung Exynos 2500': 'Galaxy Z Flip7', 'Samsung Exynos 2600': 'Galaxy S26',
    'MediaTek Dimensity 9200': 'vivo X90', 'MediaTek Dimensity 9300': 'vivo X100, OPPO Find X7', 'MediaTek Dimensity 9400': 'vivo X200, OPPO Find X8', 'MediaTek Dimensity 9500': 'vivo X300, OPPO Find X9',
    'MediaTek Helio G99': 'Galaxy A24', 'MediaTek Helio G80': 'Redmi 9, Galaxy A32', 'MediaTek Helio G90T': 'Redmi Note 8 Pro', 'MediaTek Helio G96': 'Redmi Note 11S',
    'HiSilicon Kirin 950': 'Huawei Mate 8', 'HiSilicon Kirin 960': 'Huawei P10, Huawei Mate 9', 'HiSilicon Kirin 970': 'Huawei P20 Pro, Huawei Mate 10', 'HiSilicon Kirin 990': 'Huawei P40, Huawei Mate 30',
    'HiSilicon Kirin 9010': 'Huawei Pura 70 Ultra', 'HiSilicon Kirin 9020': 'Huawei Mate 70 Pro',
    'Apple M1': 'MacBook Air 2020, MacBook Pro 13, Mac mini 2020, iMac 24, iPad Pro 2021, iPad Air 5', 'Apple M2': 'MacBook Air 2022, MacBook Pro 13, Mac mini 2023, iPad Pro 2022, iPad Air 2024, Vision Pro',
    'Apple M3': 'MacBook Air 2024, MacBook Pro 14, iMac 24, iPad Air 2025', 'Apple M1 Pro (8 core)': 'MacBook Pro 14 (2021)', 'Apple M1 Pro (10 core)': 'MacBook Pro 14 e 16 (2021)',
    'Apple M1 Max': 'MacBook Pro 14 e 16 (2021), Mac Studio 2022', 'Apple M2 Pro (10 core)': 'MacBook Pro 14 (2023), Mac mini 2023', 'Apple M2 Pro (12 core)': 'MacBook Pro 14 e 16 (2023), Mac mini 2023',
    'Apple M2 Max': 'MacBook Pro 14 e 16 (2023), Mac Studio 2023', 'Apple M3 Pro (11 core)': 'MacBook Pro 14 (2023)', 'Apple M3 Pro (12 core)': 'MacBook Pro 14 e 16 (2023)',
    'Apple M3 Max (14 core)': 'MacBook Pro 14 e 16 (2023)', 'Apple M3 Max (16 core)': 'MacBook Pro 14 e 16 (2023)', 'Apple M3 Ultra (28 core)': 'Mac Studio 2025', 'Apple M3 Ultra (32 core)': 'Mac Studio 2025',
    'Apple M4 (8 core)': 'iMac 24 (2024)', 'Apple M4 (9 core)': 'iPad Pro 2024', 'Apple M4 Pro (12 core)': 'MacBook Pro 14 (2024), Mac mini 2024', 'Apple M4 Pro (14 core)': 'MacBook Pro 14 e 16 (2024), Mac mini 2024',
    'Apple M4 Max (14 core)': 'MacBook Pro 14 e 16 (2024), Mac Studio 2025', 'Apple M4 Max (16 core)': 'MacBook Pro 14 e 16 (2024), Mac Studio 2025',
})
