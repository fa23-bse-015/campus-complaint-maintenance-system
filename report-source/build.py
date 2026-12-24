from rl import *
import sec1_3, sec4_7, sec8_12
doc=Doc("CCMS_Project_Management_Report.pdf",title="Project Management Plan & Report - CCMS",author="Amna Khan",subject="CSE-494 Final-term Fall-2026")
story=sec1_3.cover()+sec1_3.toc()+sec1_3.s1()+sec1_3.s2()+sec1_3.s3()+sec4_7.s4()+sec4_7.s5()+sec4_7.s6()+sec4_7.s7()+sec8_12.s8()+sec8_12.s9()+sec8_12.s10()+sec8_12.s11()+sec8_12.s12()
doc.multiBuild(story)
print("built")
