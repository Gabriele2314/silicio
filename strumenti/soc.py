"""Tabella curata dei chip ARM (telefoni, tablet, Chromebook, schede) e affini.

Colonne: sigle | nome | anno | core | microarchitettura | nm | isa | consumo | uso
consumo: a=2,5 W  b=4 W  c=5 W  d=7 W  e=9 W  f=12 W  (sempre stime: i produttori non lo dichiarano)
         oppure un numero quando il dato e' noto
isa: 9=ARMv9 8=ARMv8 7=ARMv7 6=ARMv6 R=RISC-V
uso: t=telefoni e tablet  p=portatile/Chromebook  e=embedded, TV box e schede  s=server
"""
CLASSI_W = {'a': 2.5, 'b': 4, 'c': 5, 'd': 7, 'e': 9, 'f': 12}
ISA = {'9': 'ARMv9 (64 bit)', '8': 'ARMv8 (64 bit)', '7': 'ARMv7 (32 bit)', '6': 'ARMv6 (32 bit)', 'R': 'RISC-V (64 bit)'}

QUALCOMM = """
QSD8250,QSD8650|Snapdragon S1 QSD8250|2009|1|Scorpion|65|7|a|t
MSM7225,MSM7225A,MSM7227,MSM7227A,MSM7627A|Snapdragon S1 MSM7227|2010|1|ARM11|65|6|a|t
MSM7230,MSM8255,MSM8655,MSM7630|Snapdragon S2|2010|1|Scorpion|45|7|a|t
MSM8260,MSM8660,APQ8060|Snapdragon S3|2011|2|Scorpion|45|7|a|t
MSM8225,MSM8625,MSM8225Q,MSM8625Q|Snapdragon S4 Play|2012|4|Cortex-A5|45|7|a|t
MSM8960,MSM8260A,MSM8660A,APQ8060A,MSM8227,MSM8627,MSM8230,MSM8930,MSM8630,APQ8030|Snapdragon S4 Plus|2012|2|Krait|28|7|a|t
APQ8064,MSM8960T,MSM8960AB|Snapdragon S4 Pro|2012|4|Krait|28|7|b|t
MSM8210,MSM8610,MSM8212,MSM8612,MSM8110|Snapdragon 200|2013|4|Cortex-A7|28|7|a|t
MSM8208,MSM8905|Snapdragon 205|2017|2|Cortex-A7|28|7|a|t
MSM8909,APQ8009,MSM8209|Snapdragon 210|2014|4|Cortex-A7|28|7|a|t
QM215|Snapdragon 215|2019|4|Cortex-A53|28|8|a|t
MSM8226,MSM8926,MSM8928,MSM8228,MSM8626,MSM8026,APQ8026,MSM8230AB,MSM8930AB|Snapdragon 400|2013|4|Cortex-A7|28|7|a|t
MSM8916,APQ8016,MSM8216|Snapdragon 410|2014|4|Cortex-A53|28|8|a|t
MSM8929|Snapdragon 415|2015|8|Cortex-A53|28|8|b|t
MSM8917,APQ8017|Snapdragon 425|2016|4|Cortex-A53|28|8|a|t
MSM8920|Snapdragon 427|2016|4|Cortex-A53|28|8|a|t
SDM429|Snapdragon 429|2018|4|Cortex-A53|12|8|a|t
MSM8937|Snapdragon 430|2016|8|Cortex-A53|28|8|b|t
MSM8940|Snapdragon 435|2016|8|Cortex-A53|28|8|b|t
SDM439|Snapdragon 439|2018|8|Cortex-A53|12|8|b|t
SDM450|Snapdragon 450|2017|8|Cortex-A53|14|8|b|t
SM4250|Snapdragon 460|2020|8|Kryo 240 (4x A73 + 4x A53)|11|8|b|t
SM4350,HOLI|Snapdragon 480|2021|8|Kryo 460 (2x A76 + 6x A55)|8|8|c|t
SM4375|Snapdragon 4 Gen 1|2022|8|2x Cortex-A78 + 6x A55|6|8|c|t
SM4450,RAVELIN|Snapdragon 4 Gen 2|2023|8|2x Cortex-A78 + 6x A55|4|8|c|t
SM4635|Snapdragon 4s Gen 2|2024|8|2x Cortex-A78 + 6x A55|4|8|c|t
APQ8064T,APQ8064AB|Snapdragon 600|2013|4|Krait 300|28|7|b|t
MSM8936|Snapdragon 610|2015|4|Cortex-A53|28|8|b|t
MSM8939,APQ8039|Snapdragon 615|2015|8|Cortex-A53|28|8|b|t
MSM8952|Snapdragon 617|2015|8|Cortex-A53|28|8|b|t
MSM8956,APQ8056|Snapdragon 650|2016|6|2x Cortex-A72 + 4x A53|28|8|c|t
MSM8976,APQ8076|Snapdragon 652|2016|8|4x Cortex-A72 + 4x A53|28|8|c|t
MSM8976PRO,MSM8976SG|Snapdragon 653|2016|8|4x Cortex-A72 + 4x A53|28|8|c|t
MSM8953,APQ8053|Snapdragon 625|2016|8|Cortex-A53|14|8|b|t
MSM8953PRO|Snapdragon 626|2016|8|Cortex-A53|14|8|b|t
SDM630|Snapdragon 630|2017|8|Cortex-A53|14|8|b|t
SDM632|Snapdragon 632|2018|8|Kryo 250 (4x A73 + 4x A53)|14|8|c|t
SDM636|Snapdragon 636|2017|8|Kryo 260 (4x A73 + 4x A53)|14|8|c|t
SDM660,SDA660|Snapdragon 660|2017|8|Kryo 260 (4x A73 + 4x A53)|14|8|c|t
SM6115,BENGAL|Snapdragon 662|2020|8|Kryo 260 (4x A73 + 4x A53)|11|8|b|t
SM6125,TRINKET|Snapdragon 665|2019|8|Kryo 260 (4x A73 + 4x A53)|11|8|b|t
SDM670|Snapdragon 670|2018|8|Kryo 360 (2x A75 + 6x A55)|10|8|c|t
SM6150|Snapdragon 675|2018|8|Kryo 460 (2x A76 + 6x A55)|11|8|c|t
SM6225,KHAJE|Snapdragon 680|2021|8|Kryo 265 (4x A73 + 4x A53)|6|8|b|t
SM6225-AD|Snapdragon 685|2023|8|Kryo 265 (4x A73 + 4x A53)|6|8|b|t
SM6350,LAGOON|Snapdragon 690|2020|8|Kryo 560 (2x A77 + 6x A55)|8|8|c|t
SM6375,BLAIR|Snapdragon 695|2021|8|Kryo 660 (2x A78 + 6x A55)|6|8|c|t
SM6450|Snapdragon 6 Gen 1|2022|8|4x Cortex-A78 + 4x A55|4|8|c|t
SM6475|Snapdragon 6 Gen 3|2024|8|4x Cortex-A78 + 4x A55|4|8|c|t
SM6650|Snapdragon 6 Gen 4|2025|8|4x Cortex-A720 + 4x A520|4|9|c|t
SM6850|Snapdragon 6 Gen 5|2026|8|Kryo|4|9|c|t
SDM710|Snapdragon 710|2018|8|Kryo 360 (2x A75 + 6x A55)|10|8|c|t
SDM712|Snapdragon 712|2019|8|Kryo 360 (2x A75 + 6x A55)|10|8|c|t
SM7125,ATOLL|Snapdragon 720G|2020|8|Kryo 465 (2x A76 + 6x A55)|8|8|c|t
SM7150,SDMMAGPIE|Snapdragon 730|2019|8|Kryo 470 (2x A76 + 6x A55)|8|8|c|t
SM7225|Snapdragon 750G|2020|8|Kryo 570 (2x A77 + 6x A55)|8|8|c|t
SM7250,LITO|Snapdragon 765G|2020|8|Kryo 475 (2x A76 + 6x A55)|7|8|c|t
SM7325,YUPIK|Snapdragon 778G|2021|8|Kryo 670 (4x A78 + 4x A55)|6|8|d|t
SM7350,SHIMA|Snapdragon 780G|2021|8|Kryo 670 (4x A78 + 4x A55)|5|8|d|t
SM7450,DIWALI|Snapdragon 7 Gen 1|2022|8|4x Cortex-A710 + 4x A510|4|9|d|t
SM7435,PARROT|Snapdragon 7s Gen 2|2023|8|4x Cortex-A78 + 4x A55|4|8|c|t
SM7475,UKEE|Snapdragon 7+ Gen 2|2023|8|Cortex-X2 + 3x A710 + 4x A510|4|9|e|t
SM7550,CROW|Snapdragon 7 Gen 3|2023|8|4x Cortex-A715 + 4x A510|4|9|d|t
SM7675|Snapdragon 7+ Gen 3|2024|8|Cortex-X4 + 4x A720 + 3x A520|4|9|e|t
SM7635,VOLCANO|Snapdragon 7s Gen 3|2024|8|4x Cortex-A720 + 4x A520|4|9|c|t
SM7750|Snapdragon 7 Gen 4|2025|8|5x Cortex-A720 + 3x A520|4|9|d|t
MSM8974,APQ8074,MSM8674|Snapdragon 800|2013|4|Krait 400|28|7|c|t
MSM8974PRO,MSM8974AB,MSM8974AC,MSM8974PRO-AB,MSM8974PRO-AC,MSM8974PRO-AA|Snapdragon 801|2014|4|Krait 400|28|7|c|t
APQ8084|Snapdragon 805|2014|4|Krait 450|28|7|c|t
MSM8992|Snapdragon 808|2015|6|2x Cortex-A57 + 4x A53|20|8|d|t
MSM8994|Snapdragon 810|2015|8|4x Cortex-A57 + 4x A53|20|8|d|t
MSM8996,APQ8096|Snapdragon 820|2016|4|Kryo|14|8|d|t
MSM8996PRO,MSM8996SG,MSM8996PRO-AB,MSM8996PRO-AC|Snapdragon 821|2016|4|Kryo|14|8|d|t
MSM8998,APQ8098|Snapdragon 835|2017|8|Kryo 280 (4x A73 + 4x A53)|10|8|d|t
SDM845|Snapdragon 845|2018|8|Kryo 385 (4x A75 + 4x A55)|10|8|d|t
SM8150,MSMNILE|Snapdragon 855|2019|8|Kryo 485 (4x A76 + 4x A55)|7|8|d|t
SM8150P,SM8150-AC|Snapdragon 855+|2019|8|Kryo 485 (4x A76 + 4x A55)|7|8|d|t
SM8250,KONA|Snapdragon 865|2020|8|Kryo 585 (4x A77 + 4x A55)|7|8|d|t
SM8250-AC,SM8250_AC|Snapdragon 870|2021|8|Kryo 585 (4x A77 + 4x A55)|7|8|d|t
SM8350,LAHAINA|Snapdragon 888|2021|8|Cortex-X1 + 3x A78 + 4x A55|5|8|e|t
SM8450,TARO|Snapdragon 8 Gen 1|2022|8|Cortex-X2 + 3x A710 + 4x A510|4|9|e|t
SM8475,CAPE|Snapdragon 8+ Gen 1|2022|8|Cortex-X2 + 3x A710 + 4x A510|4|9|e|t
SM8550,KALAMA|Snapdragon 8 Gen 2|2022|8|Cortex-X3 + 4x A715/A710 + 3x A510|4|9|e|t
SM8635,CLIFFS|Snapdragon 8s Gen 3|2024|8|Cortex-X4 + 4x A720 + 3x A520|4|9|e|t
SM8650,PINEAPPLE|Snapdragon 8 Gen 3|2023|8|Cortex-X4 + 5x A720 + 2x A520|4|9|f|t
SM8735|Snapdragon 8s Gen 4|2025|8|Cortex-X4 + 7x A720|4|9|e|t
SM8750,SUN|Snapdragon 8 Elite|2024|8|Oryon (2 prime + 6)|3|8|f|t
SM8845|Snapdragon 8 Gen 5|2025|8|Oryon (2 prime + 6)|3|8|f|t
SM8850,CANOE|Snapdragon 8 Elite Gen 5|2025|8|Oryon (2 prime + 6)|3|8|f|t
SC7180|Snapdragon 7c|2020|8|Kryo 468 (2x A76 + 6x A55)|8|8|7|p
SC7280|Snapdragon 7c+ Gen 3|2021|8|4x Cortex-A78 + 4x A55|6|8|7|p
QCS6490,QCM6490|Dragonwing QCS6490|2021|8|Kryo 670 (4x A78 + 4x A55)|6|8|d|e
QCS5430,QCM5430|Dragonwing QCS5430|2023|6|Kryo (2x A78 + 4x A55)|6|8|c|e
QCM2290,QCS2290,QRB2210|Qualcomm QCM2290|2021|4|Cortex-A53|11|8|a|e
QCM4290,QCS4290|Qualcomm QCM4290|2020|8|Kryo 260 (4x A73 + 4x A53)|11|8|b|e
QCS8550,QCM8550|Dragonwing QCS8550|2023|8|Cortex-X3 + 4x A715/A710 + 3x A510|4|9|e|e
QCS8250|Qualcomm QCS8250|2021|8|Kryo 585 (4x A77 + 4x A55)|7|8|d|e
QCS605|Qualcomm QCS605|2018|8|Kryo 300 (2x A75 + 6x A55)|10|8|c|e
QCS610|Qualcomm QCS610|2020|8|Kryo 460 (2x A76 + 6x A55)|11|8|c|e
SW5100|Snapdragon W5 Gen 1|2022|4|Cortex-A53|4|8|1|t
SXR2130,SXR2130P|Snapdragon XR2|2020|8|Kryo 585 (4x A77 + 4x A55)|7|8|d|t
SXR2230P,SXR2230|Snapdragon XR2 Gen 2|2023|6|Kryo|4|9|d|t
SG4150P|Snapdragon G1|2023|8|Kryo (4x A73 + 4x A53)|11|8|b|t
SG8175P|Snapdragon G3x Gen 1|2021|8|Cortex-X1 + 3x A78 + 4x A55|5|8|f|t
SG8275P|Snapdragon G3x Gen 2|2023|8|Cortex-X3 + 4x A715/A710 + 3x A510|4|9|f|t
"""

MEDIATEK = """
MT6515,MT6575|MediaTek MT6575|2012|1|Cortex-A9|40|7|a|t
MT6517,MT6577,MT8377|MediaTek MT6577|2012|2|Cortex-A9|40|7|a|t
MT6570,MT6571|MediaTek MT6571|2014|2|Cortex-A7|28|7|a|t
MT6572,MT6572M|MediaTek MT6572|2013|2|Cortex-A7|28|7|a|t
MT6580,MT6580M|MediaTek MT6580|2015|4|Cortex-A7|28|7|a|t
MT6582,MT6582M,MT8382|MediaTek MT6582|2013|4|Cortex-A7|28|7|a|t
MT6589,MT6589T,MT8389|MediaTek MT6589|2013|4|Cortex-A7|28|7|a|t
MT6592,MT8392|MediaTek MT6592|2013|8|Cortex-A7|28|7|b|t
MT6595|MediaTek MT6595|2014|8|4x Cortex-A17 + 4x A7|28|7|c|t
MT6732|MediaTek MT6732|2014|4|Cortex-A53|28|8|a|t
MT6735,MT6735M,MT6735P,MT8735|MediaTek MT6735|2015|4|Cortex-A53|28|8|a|t
MT6737,MT6737T,MT6737M|MediaTek MT6737|2016|4|Cortex-A53|28|8|a|t
MT6738|MediaTek MT6738|2016|4|Cortex-A53|28|8|a|t
MT6739|MediaTek MT6739|2017|4|Cortex-A53|28|8|a|t
MT6750,MT6750T|MediaTek MT6750|2016|8|Cortex-A53|28|8|b|t
MT6752|MediaTek MT6752|2014|8|Cortex-A53|28|8|b|t
MT6753|MediaTek MT6753|2015|8|Cortex-A53|28|8|b|t
MT6755,MT6755M|MediaTek Helio P10|2015|8|Cortex-A53|28|8|b|t
MT6757|MediaTek Helio P20|2016|8|Cortex-A53|16|8|b|t
MT6757CD|MediaTek Helio P25|2017|8|Cortex-A53|16|8|b|t
MT6758|MediaTek Helio P30|2017|8|Cortex-A53|16|8|b|t
MT6761|MediaTek Helio A22|2018|4|Cortex-A53|12|8|a|t
MT6762|MediaTek Helio P22|2018|8|Cortex-A53|12|8|b|t
MT6763,MT6763T|MediaTek Helio P23|2017|8|Cortex-A53|16|8|b|t
MT6765|MediaTek Helio P35|2018|8|Cortex-A53|12|8|b|t
MT6768|MediaTek Helio P65|2019|8|2x Cortex-A75 + 6x A55|12|8|b|t
MT6769|MediaTek Helio G80|2020|8|2x Cortex-A75 + 6x A55|12|8|b|t
MT6771|MediaTek Helio P60|2018|8|4x Cortex-A73 + 4x A53|12|8|c|t
MT6779|MediaTek Helio P90|2019|8|2x Cortex-A75 + 6x A55|12|8|c|t
MT6781|MediaTek Helio G96|2021|8|2x Cortex-A76 + 6x A55|12|8|c|t
MT6785|MediaTek Helio G90T|2019|8|2x Cortex-A76 + 6x A55|12|8|c|t
MT6789|MediaTek Helio G99|2022|8|2x Cortex-A76 + 6x A55|6|8|c|t
MT6795|MediaTek Helio X10|2015|8|Cortex-A53|28|8|c|t
MT6797,MT6797M,MT6797T|MediaTek Helio X20|2016|10|2x Cortex-A72 + 8x A53|20|8|d|t
MT6799|MediaTek Helio X30|2017|10|2x Cortex-A73 + 4x A53 + 4x A35|10|8|d|t
MT6833|MediaTek Dimensity 700|2020|8|2x Cortex-A76 + 6x A55|7|8|c|t
MT6835|MediaTek Dimensity 6100+|2023|8|2x Cortex-A76 + 6x A55|6|8|c|t
MT6853|MediaTek Dimensity 720|2020|8|2x Cortex-A76 + 6x A55|7|8|c|t
MT6855|MediaTek Dimensity 7020|2023|8|2x Cortex-A78 + 6x A55|6|8|c|t
MT6858|MediaTek MT6858|2025|8|ARM|6|8|c|t
MT6873|MediaTek Dimensity 800|2020|8|4x Cortex-A76 + 4x A55|7|8|c|t
MT6875|MediaTek Dimensity 820|2020|8|4x Cortex-A76 + 4x A55|7|8|c|t
MT6877|MediaTek Dimensity 900|2021|8|2x Cortex-A78 + 6x A55|6|8|c|t
MT6878|MediaTek Dimensity 7300|2024|8|4x Cortex-A78 + 4x A55|4|8|c|t
MT6879|MediaTek Dimensity 1050|2022|8|2x Cortex-A78 + 6x A55|6|8|c|t
MT6883|MediaTek Dimensity 1000C|2020|8|4x Cortex-A77 + 4x A55|7|8|d|t
MT6885|MediaTek Dimensity 1000L|2020|8|4x Cortex-A77 + 4x A55|7|8|d|t
MT6889|MediaTek Dimensity 1000+|2020|8|4x Cortex-A77 + 4x A55|7|8|d|t
MT6886|MediaTek Dimensity 7200|2023|8|2x Cortex-A715 + 6x A510|4|9|c|t
MT6891|MediaTek Dimensity 1100|2021|8|4x Cortex-A78 + 4x A55|6|8|d|t
MT6893|MediaTek Dimensity 1200|2021|8|4x Cortex-A78 + 4x A55|6|8|d|t
MT6895|MediaTek Dimensity 8100|2022|8|4x Cortex-A78 + 4x A55|5|8|d|t
MT6896|MediaTek Dimensity 8200|2022|8|4x Cortex-A78 + 4x A55|4|8|d|t
MT6897|MediaTek Dimensity 8300|2023|8|4x Cortex-A715 + 4x A510|4|9|e|t
MT6899|MediaTek Dimensity 8400|2024|8|8x Cortex-A725|4|9|e|t
MT6983|MediaTek Dimensity 9000|2022|8|Cortex-X2 + 3x A710 + 4x A510|4|9|e|t
MT6985|MediaTek Dimensity 9200|2022|8|Cortex-X3 + 3x A715 + 4x A510|4|9|e|t
MT6989|MediaTek Dimensity 9300|2023|8|4x Cortex-X4 + 4x A720|4|9|f|t
MT6991|MediaTek Dimensity 9400|2024|8|Cortex-X925 + 3x X4 + 4x A720|3|9|f|t
MT6993|MediaTek Dimensity 9500|2025|8|C1-Ultra + 3x C1-Premium + 4x C1-Pro|3|9|f|t
MT8121,MT8125|MediaTek MT8125|2013|4|Cortex-A7|28|7|a|t
MT8127|MediaTek MT8127|2014|4|Cortex-A7|28|7|a|t
MT8135|MediaTek MT8135|2013|4|2x Cortex-A15 + 2x A7|28|7|b|t
MT8161|MediaTek MT8161|2014|4|Cortex-A53|28|8|a|t
MT8163|MediaTek MT8163|2015|4|Cortex-A53|28|8|a|t
MT8165|MediaTek MT8165|2014|4|Cortex-A53|28|8|a|t
MT8167|MediaTek MT8167|2016|4|Cortex-A35|28|8|a|t
MT8168|MediaTek MT8168|2019|4|Cortex-A53|12|8|a|t
MT8173,MT8173C|MediaTek MT8173|2015|4|2x Cortex-A72 + 2x A53|28|8|b|p
MT8176|MediaTek MT8176|2016|6|2x Cortex-A72 + 4x A53|28|8|c|t
MT8183|MediaTek Kompanio 500|2019|8|4x Cortex-A73 + 4x A53|12|8|c|p
MT8186|MediaTek Kompanio 520|2022|8|2x Cortex-A76 + 6x A55|12|8|c|p
MT8188|MediaTek Kompanio 838|2023|8|2x Cortex-A78 + 6x A55|6|8|c|p
MT8192|MediaTek Kompanio 820|2020|8|4x Cortex-A76 + 4x A55|7|8|c|p
MT8195|MediaTek Kompanio 1200|2021|8|4x Cortex-A78 + 4x A55|6|8|d|p
MT8196|MediaTek Kompanio Ultra 910|2025|8|Cortex-X925 + 3x X4 + 4x A720|3|9|f|p
MT8312|MediaTek MT8312|2013|2|Cortex-A7|28|7|a|t
MT8317,MT8317T|MediaTek MT8317|2012|2|Cortex-A9|40|7|a|t
MT8321|MediaTek MT8321|2015|4|Cortex-A7|28|7|a|t
MT8516|MediaTek MT8516|2017|4|Cortex-A35|28|8|a|e
MT8765|MediaTek MT8765|2018|4|Cortex-A53|28|8|a|t
MT8766|MediaTek MT8766|2019|4|Cortex-A53|12|8|a|t
MT8768|MediaTek MT8768|2019|8|Cortex-A53|12|8|b|t
MT8771|MediaTek MT8771|2021|8|2x Cortex-A76 + 6x A55|7|8|c|t
MT8781|MediaTek MT8781|2022|8|2x Cortex-A76 + 6x A55|6|8|c|t
MT8783|MediaTek MT8783|2013|8|Cortex-A53|28|8|b|t
MT8786|MediaTek MT8786|2021|8|2x Cortex-A75 + 6x A55|12|8|b|t
MT8788|MediaTek MT8788|2018|8|4x Cortex-A73 + 4x A53|12|8|c|t
MT8791|MediaTek Kompanio 900T|2021|8|2x Cortex-A78 + 6x A55|6|8|c|t
MT8792|MediaTek MT8792|2024|8|4x Cortex-A715 + 4x A510|4|9|e|t
MT8797|MediaTek Kompanio 1300T|2021|8|4x Cortex-A78 + 4x A55|6|8|d|t
"""

SAMSUNG = """
EXYNOS3110|Samsung Exynos 3110|2010|1|Cortex-A8|45|7|a|t
EXYNOS4210|Samsung Exynos 4210|2011|2|Cortex-A9|45|7|a|t
EXYNOS4212|Samsung Exynos 4212|2011|2|Cortex-A9|32|7|a|t
EXYNOS4412,EXYNOS4X12|Samsung Exynos 4412|2012|4|Cortex-A9|32|7|b|t
EXYNOS3250|Samsung Exynos 3250|2014|2|Cortex-A7|28|7|1|t
EXYNOS3470|Samsung Exynos 3470|2014|4|Cortex-A7|28|7|a|t
EXYNOS3475|Samsung Exynos 3475|2015|4|Cortex-A7|28|7|a|t
EXYNOS4415|Samsung Exynos 4415|2014|4|Cortex-A9|28|7|a|t
EXYNOS5250|Samsung Exynos 5250|2012|2|Cortex-A15|32|7|c|t
EXYNOS5260|Samsung Exynos 5260|2014|6|2x Cortex-A15 + 4x A7|28|7|c|t
EXYNOS5410|Samsung Exynos 5410|2013|8|4x Cortex-A15 + 4x A7|28|7|c|t
EXYNOS5420,EXYNOS5422,EXYNOS5800|Samsung Exynos 5420|2013|8|4x Cortex-A15 + 4x A7|28|7|c|t
EXYNOS5430|Samsung Exynos 5430|2014|8|4x Cortex-A15 + 4x A7|20|7|c|t
EXYNOS5433,EXYNOS7410|Samsung Exynos 5433|2014|8|4x Cortex-A57 + 4x A53|20|8|c|t
EXYNOS7420|Samsung Exynos 7420|2015|8|4x Cortex-A57 + 4x A53|14|8|d|t
EXYNOS7570|Samsung Exynos 7570|2016|4|Cortex-A53|14|8|a|t
EXYNOS7580|Samsung Exynos 7580|2015|8|Cortex-A53|28|8|b|t
EXYNOS7650|Samsung Exynos 7650|2016|8|4x Cortex-A72 + 4x A53|28|8|c|t
EXYNOS7870|Samsung Exynos 7870|2016|8|Cortex-A53|14|8|b|t
EXYNOS7872|Samsung Exynos 7872|2018|6|2x Cortex-A73 + 4x A53|14|8|b|t
EXYNOS7880|Samsung Exynos 7880|2017|8|Cortex-A53|14|8|b|t
EXYNOS7883|Samsung Exynos 7883|2018|8|2x Cortex-A73 + 6x A53|14|8|b|t
EXYNOS7884,EXYNOS7884B|Samsung Exynos 7884|2018|8|2x Cortex-A73 + 6x A53|14|8|b|t
EXYNOS7885|Samsung Exynos 7885|2018|8|2x Cortex-A73 + 6x A53|14|8|b|t
EXYNOS7904|Samsung Exynos 7904|2019|8|2x Cortex-A73 + 6x A53|14|8|b|t
EXYNOS850,S5E3830|Samsung Exynos 850|2020|8|Cortex-A55|8|8|b|t
EXYNOS8890|Samsung Exynos 8890|2016|8|4x Exynos M1 + 4x A53|14|8|d|t
EXYNOS8895|Samsung Exynos 8895|2017|8|4x Exynos M2 + 4x A53|10|8|d|t
EXYNOS9609|Samsung Exynos 9609|2019|8|4x Cortex-A73 + 4x A53|10|8|c|t
EXYNOS9610|Samsung Exynos 9610|2018|8|4x Cortex-A73 + 4x A53|10|8|c|t
EXYNOS9611|Samsung Exynos 9611|2019|8|4x Cortex-A73 + 4x A53|10|8|c|t
EXYNOS980,EXYNOS9630|Samsung Exynos 980|2019|8|2x Cortex-A77 + 6x A55|8|8|c|t
EXYNOS9810|Samsung Exynos 9810|2018|8|4x Exynos M3 + 4x A55|10|8|d|t
EXYNOS9820|Samsung Exynos 9820|2019|8|2x Exynos M4 + 2x A75 + 4x A55|8|8|d|t
EXYNOS9825|Samsung Exynos 9825|2019|8|2x Exynos M4 + 2x A75 + 4x A55|7|8|d|t
EXYNOS990|Samsung Exynos 990|2020|8|2x Exynos M5 + 2x A76 + 4x A55|7|8|e|t
EXYNOS1080|Samsung Exynos 1080|2020|8|4x Cortex-A78 + 4x A55|5|8|d|t
EXYNOS2100|Samsung Exynos 2100|2021|8|Cortex-X1 + 3x A78 + 4x A55|5|8|e|t
S5E8825|Samsung Exynos 1280|2022|8|2x Cortex-A78 + 6x A55|5|8|c|t
S5E8535|Samsung Exynos 1330|2023|8|2x Cortex-A78 + 6x A55|5|8|c|t
S5E8835|Samsung Exynos 1380|2023|8|4x Cortex-A78 + 4x A55|5|8|c|t
S5E8845|Samsung Exynos 1480|2024|8|4x Cortex-A78 + 4x A55|4|8|c|t
S5E8855|Samsung Exynos 1580|2024|8|4x Cortex-A720 + 4x A520|4|9|d|t
S5E8865|Samsung Exynos 1680|2026|8|5x Cortex-A720 + 3x A520|4|9|d|t
S5E9925|Samsung Exynos 2200|2022|8|Cortex-X2 + 3x A710 + 4x A510|4|9|e|t
S5E9945|Samsung Exynos 2400|2024|10|Cortex-X4 + 5x A720 + 4x A520|4|9|f|t
S5E9955|Samsung Exynos 2500|2025|10|Cortex-X925 + 7x A725 + 2x A520|3|9|f|t
S5E9965|Samsung Exynos 2600|2025|10|C1-Ultra + 3x C1-Pro + 6x C1-Pro|2|9|f|t
S5E5515|Samsung Exynos W920|2021|2|Cortex-A55|5|8|1|t
S5E5535|Samsung Exynos W1000|2024|5|Cortex-A78 + 4x A55|3|8|1|t
"""

GOOGLE = """
GS101,TENSOR|Google Tensor|2021|8|2x Cortex-X1 + 2x A76 + 4x A55|5|8|e|t
GS201,TENSORG2|Google Tensor G2|2022|8|2x Cortex-X1 + 2x A78 + 4x A55|5|8|e|t
ZUMA,TENSORG3|Google Tensor G3|2023|9|Cortex-X3 + 4x A715 + 4x A510|4|9|e|t
ZUMAPRO,TENSORG4|Google Tensor G4|2024|8|Cortex-X4 + 3x A720 + 4x A520|4|9|e|t
LAGUNA,TENSORG5|Google Tensor G5|2025|8|Cortex-X4 + 5x A725 + 2x A520|3|9|e|t
MALIBU,TENSORG6|Google Tensor G6|2026|7|C1-Ultra + 6x C1-Pro|3|9|e|t
"""

HISILICON = """
KIRIN620,HI6220,HI6210SFT|HiSilicon Kirin 620|2015|8|Cortex-A53|28|8|b|t
KIRIN650,KIRIN655,KIRIN658,KIRIN659,HI6250|HiSilicon Kirin 650|2016|8|Cortex-A53|16|8|b|t
KIRIN710,HI6260|HiSilicon Kirin 710|2018|8|4x Cortex-A73 + 4x A53|12|8|c|t
KIRIN810,HI6280|HiSilicon Kirin 810|2019|8|2x Cortex-A76 + 6x A55|7|8|c|t
KIRIN820|HiSilicon Kirin 820|2020|8|4x Cortex-A76 + 4x A55|7|8|c|t
KIRIN910,HI6620|HiSilicon Kirin 910|2014|4|Cortex-A9|28|7|b|t
KIRIN920,HI3630|HiSilicon Kirin 920|2014|8|4x Cortex-A15 + 4x A7|28|7|c|t
KIRIN930,KIRIN935,HI3635|HiSilicon Kirin 930|2015|8|Cortex-A53|28|8|c|t
KIRIN950,KIRIN955,HI3650|HiSilicon Kirin 950|2015|8|4x Cortex-A72 + 4x A53|16|8|d|t
KIRIN960,HI3660|HiSilicon Kirin 960|2016|8|4x Cortex-A73 + 4x A53|16|8|d|t
KIRIN970,HI3670|HiSilicon Kirin 970|2017|8|4x Cortex-A73 + 4x A53|10|8|d|t
KIRIN980,HI3680|HiSilicon Kirin 980|2018|8|4x Cortex-A76 + 4x A55|7|8|d|t
KIRIN985|HiSilicon Kirin 985|2020|8|4x Cortex-A76 + 4x A55|7|8|d|t
KIRIN990,HI3690|HiSilicon Kirin 990|2019|8|4x Cortex-A76 + 4x A55|7|8|d|t
KIRIN9000,HI36A0|HiSilicon Kirin 9000|2020|8|4x Cortex-A77 + 4x A55|5|8|e|t
KIRIN9000S|HiSilicon Kirin 9000S|2023|8|TaiShan V120 + Cortex-A510|7|9|e|t
KIRIN9010|HiSilicon Kirin 9010|2024|8|TaiShan V121 + Cortex-A510|7|9|e|t
KIRIN9020|HiSilicon Kirin 9020|2024|8|TaiShan + Cortex-A510|7|9|e|t
KIRIN8000|HiSilicon Kirin 8000|2024|8|Cortex-A77 + Cortex-A55|7|8|d|t
"""

UNISOC = """
SC7715,SC6820|Spreadtrum SC7715|2014|1|Cortex-A7|28|7|a|t
SC7727,SC7730|Spreadtrum SC7730|2014|4|Cortex-A7|28|7|a|t
SC7731,SC7731C,SC7731G,SC8830,SC8830A,SCX15,SCX35,SC7735|Spreadtrum SC7731|2014|4|Cortex-A7|28|7|a|t
SC7731E|Unisoc SC7731E|2018|4|Cortex-A7|28|7|a|t
SC9820E|Unisoc SC9820E|2019|2|Cortex-A53|28|8|a|t
SC9830,SC9830A,SC9832,SC9832A,SC9838,SCX35L|Spreadtrum SC9832|2015|4|Cortex-A7|28|7|a|t
SC9832E|Unisoc SC9832E|2018|4|Cortex-A53|28|8|a|t
SC9850,SC9850K|Spreadtrum SC9850|2017|4|Cortex-A7|28|7|a|t
SC9860|Spreadtrum SC9860|2016|8|Cortex-A53|16|8|b|t
SC9863,SC9863A,SC9863A1|Unisoc SC9863A|2018|8|Cortex-A55|28|8|b|t
T310,UMS312|Unisoc Tiger T310|2019|4|Cortex-A75 + 3x A55|12|8|a|t
T603|Unisoc T603|2023|8|Cortex-A55|12|8|b|t
T606|Unisoc Tiger T606|2021|8|2x Cortex-A75 + 6x A55|12|8|b|t
T610|Unisoc Tiger T610|2019|8|2x Cortex-A75 + 6x A55|12|8|b|t
T612|Unisoc Tiger T612|2022|8|2x Cortex-A75 + 6x A55|12|8|b|t
T615|Unisoc T615|2024|8|2x Cortex-A75 + 6x A55|12|8|b|t
T616|Unisoc Tiger T616|2021|8|2x Cortex-A75 + 6x A55|12|8|b|t
T618,UMS512,UMS512T|Unisoc Tiger T618|2019|8|2x Cortex-A75 + 6x A55|12|8|b|t
T619|Unisoc T619|2022|8|2x Cortex-A75 + 6x A55|12|8|b|t
T620|Unisoc T620|2023|8|2x Cortex-A76 + 6x A55|6|8|c|t
T700|Unisoc Tiger T700|2021|8|2x Cortex-A75 + 6x A55|12|8|b|t
T740,T7510|Unisoc Tiger T740|2020|8|4x Cortex-A75 + 4x A55|12|8|c|t
T750|Unisoc T750|2023|8|2x Cortex-A76 + 6x A55|6|8|c|t
T760|Unisoc T760|2021|8|4x Cortex-A76 + 4x A55|6|8|c|t
T765|Unisoc T765|2023|8|2x Cortex-A76 + 6x A55|6|8|c|t
T770|Unisoc Tanggula T770|2021|8|4x Cortex-A76 + 4x A55|6|8|c|t
T820|Unisoc T820|2023|8|4x Cortex-A76 + 4x A55|6|8|c|t
T7200|Unisoc T7200|2024|8|2x Cortex-A75 + 6x A55|12|8|b|t
T7250|Unisoc T7250|2024|8|2x Cortex-A75 + 6x A55|12|8|b|t
T7255|Unisoc T7255|2024|8|2x Cortex-A75 + 6x A55|12|8|b|t
T7280|Unisoc T7280|2024|8|2x Cortex-A75 + 6x A55|12|8|b|t
T8100|Unisoc T8100|2024|8|4x Cortex-A76 + 4x A55|6|8|c|t
T8200|Unisoc T8200|2024|8|2x Cortex-A76 + 6x A55|6|8|c|t
T8300|Unisoc T8300|2025|8|2x Cortex-A78 + 6x A55|6|8|c|t
T9100|Unisoc T9100|2024|8|4x Cortex-A76 + 4x A55|6|8|c|t
"""

SCHEDE = """
BCM2835,BCM2708|Broadcom BCM2835 (Raspberry Pi 1 e Zero)|2012|1|ARM11|40|6|2|e
BCM2836,BCM2709|Broadcom BCM2836 (Raspberry Pi 2)|2015|4|Cortex-A7|40|7|3|e
BCM2837|Broadcom BCM2837 (Raspberry Pi 3)|2016|4|Cortex-A53|40|8|4|e
BCM2837B0|Broadcom BCM2837B0 (Raspberry Pi 3 B+)|2018|4|Cortex-A53|40|8|5|e
RP3A0|Raspberry Pi RP3A0 (Zero 2 W)|2021|4|Cortex-A53|40|8|2.5|e
BCM2711|Broadcom BCM2711 (Raspberry Pi 4)|2019|4|Cortex-A72|28|8|6|e
BCM2712|Broadcom BCM2712 (Raspberry Pi 5)|2023|4|Cortex-A76|16|8|10|e
RK2818,RK2918|Rockchip RK2918|2011|1|Cortex-A8|55|7|a|e
RK3026,RK3028|Rockchip RK3028|2013|2|Cortex-A9|40|7|a|e
RK3036|Rockchip RK3036|2014|2|Cortex-A7|40|7|a|e
RK3066|Rockchip RK3066|2012|2|Cortex-A9|40|7|a|e
RK3126,RK3126C|Rockchip RK3126|2014|4|Cortex-A7|40|7|a|e
RK3128,RK312X|Rockchip RK3128|2014|4|Cortex-A7|40|7|a|e
RK3168|Rockchip RK3168|2013|2|Cortex-A9|28|7|a|e
RK3188|Rockchip RK3188|2013|4|Cortex-A9|28|7|b|e
RK3228,RK3229,RK3228A,RK322X,RK3228H|Rockchip RK3229|2016|4|Cortex-A7|28|7|a|e
RK3288,RK3288W,RK3288C|Rockchip RK3288|2014|4|Cortex-A17|28|7|c|e
RK3318|Rockchip RK3318|2018|4|Cortex-A53|28|8|b|e
RK3326,RK3326S|Rockchip RK3326|2018|4|Cortex-A35|28|8|a|e
RK3328|Rockchip RK3328|2017|4|Cortex-A53|28|8|b|e
RK3368,RK3368H|Rockchip RK3368|2015|8|Cortex-A53|28|8|b|e
RK3399,RK3399PRO|Rockchip RK3399|2016|6|2x Cortex-A72 + 4x A53|28|8|d|e
RK3518|Rockchip RK3518|2024|4|Cortex-A53|28|8|a|e
RK3528,RK3528A|Rockchip RK3528|2023|4|Cortex-A53|28|8|b|e
RK3562|Rockchip RK3562|2023|4|Cortex-A53|22|8|b|e
RK3566|Rockchip RK3566|2020|4|Cortex-A55|22|8|b|e
RK3568,RK3568-B2|Rockchip RK3568|2020|4|Cortex-A55|22|8|b|e
RK3576|Rockchip RK3576|2024|8|4x Cortex-A72 + 4x A53|8|8|d|e
RK3588|Rockchip RK3588|2022|8|4x Cortex-A76 + 4x A55|8|8|10|e
RK3588S,RK3588S2|Rockchip RK3588S|2022|8|4x Cortex-A76 + 4x A55|8|8|10|e
RV1126|Rockchip RV1126|2020|4|Cortex-A7|14|7|a|e
PX30|Rockchip PX30|2018|4|Cortex-A35|28|8|a|e
A10,SUN4I|Allwinner A10|2011|1|Cortex-A8|55|7|a|e
A13,SUN5I|Allwinner A13|2012|1|Cortex-A8|55|7|a|e
A20,SUN7I|Allwinner A20|2013|2|Cortex-A7|40|7|a|e
A23|Allwinner A23|2013|2|Cortex-A7|40|7|a|e
A31,A31S,SUN6I|Allwinner A31|2012|4|Cortex-A7|40|7|a|e
A33,SUN8I|Allwinner A33|2014|4|Cortex-A7|40|7|a|e
A50,SUN8IW15P1|Allwinner A50|2019|4|Cortex-A7|28|7|a|e
A64,SUN50IW1P1|Allwinner A64|2015|4|Cortex-A53|40|8|b|e
A80,SUN9I|Allwinner A80|2014|8|4x Cortex-A15 + 4x A7|28|7|c|e
A83T,SUN8IW6P1|Allwinner A83T|2015|8|Cortex-A7|28|7|b|e
A100,A133,SUN50IW10P1,SUN50IW10|Allwinner A133|2020|4|Cortex-A53|28|8|b|e
A523,SUN55IW3P1,A527,T527,SUN55IW3|Allwinner A523|2023|8|Cortex-A55|22|8|b|e
A733,SUN60IW2P1,SUN60IW2|Allwinner A733|2024|8|2x Cortex-A76 + 6x A55|12|8|c|e
H3,H2,SUN8IW7P1|Allwinner H3|2014|4|Cortex-A7|40|7|a|e
H5|Allwinner H5|2016|4|Cortex-A53|40|8|b|e
H6,SUN50IW6P1|Allwinner H6|2017|4|Cortex-A53|28|8|b|e
H313,H616,H618,H700,SUN50IW9P1,SUN50IW9|Allwinner H616|2020|4|Cortex-A53|28|8|b|e
AML8726-MX,AML8726-M,AML8726|Amlogic AML8726-MX|2012|2|Cortex-A9|40|7|a|e
S802|Amlogic S802|2014|4|Cortex-A9|28|7|b|e
S805|Amlogic S805|2014|4|Cortex-A5|28|7|a|e
S812|Amlogic S812|2014|4|Cortex-A9|28|7|b|e
S905,GXBB|Amlogic S905|2015|4|Cortex-A53|28|8|b|e
S905X,GXL,S905W,S905D,S905L|Amlogic S905X|2016|4|Cortex-A53|28|8|b|e
S912,GXM|Amlogic S912|2016|8|Cortex-A53|28|8|b|e
S905X2,S905Y2,S905D2,G12A|Amlogic S905X2|2018|4|Cortex-A53|12|8|b|e
S905X3,S905D3,SM1|Amlogic S905X3|2019|4|Cortex-A55|12|8|b|e
S905X4,S905C2,S905Y4,SC2,S4|Amlogic S905X4|2020|4|Cortex-A35|12|8|b|e
S905X5,S905X5M,S7D,S6|Amlogic S905X5|2024|4|Cortex-A510|6|9|b|e
S922X,G12B|Amlogic S922X|2019|6|4x Cortex-A73 + 2x A53|12|8|c|e
A311D|Amlogic A311D|2019|6|4x Cortex-A73 + 2x A53|12|8|c|e
A311D2,T7|Amlogic A311D2|2021|8|4x Cortex-A73 + 4x A53|12|8|c|e
S928X,S5|Amlogic S928X|2022|5|Cortex-A76 + 4x A55|12|8|c|e
TEGRA2,TEGRA20|NVIDIA Tegra 2|2010|2|Cortex-A9|40|7|a|t
TEGRA3,TEGRA30|NVIDIA Tegra 3|2011|4|Cortex-A9|40|7|b|t
TEGRA4,TEGRA114|NVIDIA Tegra 4|2013|4|Cortex-A15|28|7|c|t
TEGRAK1,TEGRA124|NVIDIA Tegra K1|2014|4|Cortex-A15|28|7|10|t
TEGRA132|NVIDIA Tegra K1 Denver|2014|2|Denver|28|8|10|t
TEGRAX1,TEGRA210|NVIDIA Tegra X1|2015|4|Cortex-A57 + Cortex-A53|20|8|10|e
TEGRAX2,TEGRA186|NVIDIA Tegra X2|2016|6|2x Denver 2 + 4x Cortex-A57|16|8|15|e
TEGRA194,XAVIER|NVIDIA Jetson Xavier|2018|8|Carmel|12|8|30|e
TEGRA234,ORIN|NVIDIA Jetson Orin|2022|12|Cortex-A78AE|8|8|60|e
OMAP3430,OMAP3630|TI OMAP 3630|2009|1|Cortex-A8|45|7|a|t
OMAP4430|TI OMAP 4430|2011|2|Cortex-A9|45|7|a|t
OMAP4460|TI OMAP 4460|2011|2|Cortex-A9|45|7|a|t
OMAP4470|TI OMAP 4470|2012|2|Cortex-A9|45|7|a|t
"""

TABELLE = [('Qualcomm', QUALCOMM), ('MediaTek', MEDIATEK), ('Samsung', SAMSUNG), ('Google', GOOGLE),
           ('HiSilicon', HISILICON), ('Unisoc', UNISOC), ('', SCHEDE)]


def righe():
    for marca, testo in TABELLE:
        for riga in testo.strip().splitlines():
            sigle, nome, anno, core, micro, nm, isa, watt, uso = [x.strip() for x in riga.split('|')]
            if marca == 'Qualcomm' and not nome.startswith('Qualcomm'):
                nome = 'Qualcomm ' + nome
            yield {
                'sigle': sigle.split(','), 'nome': nome, 'marca': marca or nome.split()[0].replace('Raspberry', 'Raspberry Pi').replace('TI', 'Texas Instruments'),
                'anno': int(anno), 'core': int(core), 'micro': micro, 'nm': nm, 'isa': ISA[isa],
                'watt': CLASSI_W.get(watt) or float(watt), 'uso': uso}


PER_SIGLA = {}
for _r in righe():
    for _s in _r['sigle']:
        if _s in PER_SIGLA:
            raise SystemExit(f'sigla ripetuta: {_s}')
        PER_SIGLA[_s] = _r
