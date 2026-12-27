"""
build_126page_report.py
=======================
Master assembly script that compiles the complete 126-page MCA Project Report:
"MACHINE LEARNING BASED ONLINE FRAUD DETECTION"
Formatted according to SRM Institute of Science and Technology MCA Project Report standards.
Fully adheres to the university syllabus and rubric structure:
- Preliminary Pages (i – ix)
- Chapter 1: Introduction (1.1 to 1.8)
- Chapter 2: Literature Review (2.1 to 2.5)
- Chapter 3: System Analysis (3.1 to 3.5)
- Chapter 4: System Design (4.1 to 4.8)
- Chapter 5: Technologies & Tools Used (5.1 to 5.5)
- Chapter 6: Implementation (6.1 to 6.6)
- Chapter 7: Testing & Results (7.1 to 7.4)
- Chapter 8: Conclusion & Future Scope (8.1 to 8.4)
- References (Research Papers, Books, Websites)
- Appendices (Sample Source Code, Additional Screenshots / Documents)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, PageBreak
from reportlab.pdfgen import canvas

# Import Preliminary Pages (1 to 9)
from report_content_front import (
    get_page_1, get_page_2, get_page_3, get_page_4, get_page_5,
    get_page_6, get_page_7, get_page_8, get_page_9
)

# Import Chapter 1 (10 to 21)
from report_content_ch1 import (
    get_page_10, get_page_11, get_page_12, get_page_13, get_page_14,
    get_page_15, get_page_16, get_page_17, get_page_18, get_page_19,
    get_page_20, get_page_21
)

# Import Chapter 2 (22 to 34)
from report_content_ch2 import (
    get_page_22, get_page_23, get_page_24, get_page_25, get_page_26,
    get_page_27, get_page_28, get_page_29, get_page_30, get_page_31,
    get_page_32, get_page_33, get_page_34
)

# Import Chapter 3 (35 to 46)
from report_content_ch3 import (
    get_page_35, get_page_36, get_page_37, get_page_38, get_page_39,
    get_page_40, get_page_41, get_page_42, get_page_43, get_page_44,
    get_page_45, get_page_46
)

# Import Chapter 4 (47 to 64)
from report_content_ch4_part1 import (
    get_page_47, get_page_48, get_page_49, get_page_50, get_page_51,
    get_page_52, get_page_53, get_page_54, get_page_55
)
from report_content_ch4_part2 import (
    get_page_56, get_page_57, get_page_58, get_page_59, get_page_60,
    get_page_61, get_page_62, get_page_63, get_page_64
)

# Import Chapter 5 (65 to 74)
from report_content_ch5 import (
    get_page_65, get_page_66, get_page_67, get_page_68, get_page_69,
    get_page_70, get_page_71, get_page_72, get_page_73, get_page_74
)

# Import Chapter 6 (75 to 94)
from report_content_ch6_part1 import (
    get_page_75, get_page_76, get_page_77, get_page_78, get_page_79,
    get_page_80, get_page_81, get_page_82, get_page_83, get_page_84
)
from report_content_ch6_part2 import (
    get_page_85, get_page_86, get_page_87, get_page_88, get_page_89,
    get_page_90, get_page_91, get_page_92, get_page_93, get_page_94
)

# Import Chapter 7 (95 to 110)
from report_content_ch7 import (
    get_page_95, get_page_96, get_page_97, get_page_98, get_page_99,
    get_page_100, get_page_101, get_page_102, get_page_103, get_page_104,
    get_page_105, get_page_106, get_page_107, get_page_108, get_page_109,
    get_page_110
)

# Import Chapter 8 (111 to 116)
from report_content_ch8 import (
    get_page_111, get_page_112, get_page_113, get_page_114, get_page_115,
    get_page_116
)

# Import References & Appendices (117 to 126)
from report_content_refs_apps import (
    get_page_117, get_page_118, get_page_119, get_page_120,
    get_page_121, get_page_122, get_page_123, get_page_124,
    get_page_125, get_page_126
)

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically render running headers, footers,
    and exact page numbers across all 126 pages.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            page_num = self._pageNumber
            
            # Draw running header and footer for pages 2 through 126 (Page 1 is Cover)
            if page_num >= 2:
                self.saveState()
                
                # Header line and text
                self.setFont("Helvetica-Bold", 7.5)
                self.setFillColor(colors.HexColor("#1e293b"))
                self.drawString(45, 841.89 - 28, "MACHINE LEARNING BASED ONLINE FRAUD DETECTION")
                
                self.setFont("Helvetica", 7.5)
                self.setFillColor(colors.HexColor("#64748b"))
                self.drawRightString(595.27 - 45, 841.89 - 28, "MCA PROJECT REPORT")
                
                self.setStrokeColor(colors.HexColor("#cbd5e1"))
                self.setLineWidth(0.5)
                self.line(45, 841.89 - 32, 595.27 - 45, 841.89 - 32)
                
                # Footer line and text
                self.line(45, 38, 595.27 - 45, 38)
                
                self.setFont("Helvetica", 7.5)
                self.setFillColor(colors.HexColor("#64748b"))
                self.drawString(45, 26, "DEPARTMENT OF COMPUTER APPLICATIONS, SRMIST")
                
                self.setFont("Helvetica-Bold", 9)
                self.setFillColor(colors.HexColor("#0f172a"))
                self.drawRightString(595.27 - 45, 26, f"{page_num}")
                
                self.restoreState()
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

def generate_report():
    output_filename = "Machine_Learning_Based_Online_Fraud_Detection_Project_Report.pdf"
    print(f"[*] Compiling 126-page Comprehensive Project Report: {output_filename} ...")
    
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=A4,
        leftMargin=45,
        rightMargin=45,
        topMargin=45,
        bottomMargin=45
    )
    
    page_getters = [
        # Preliminary Pages (1 to 9)
        get_page_1, get_page_2, get_page_3, get_page_4, get_page_5,
        get_page_6, get_page_7, get_page_8, get_page_9,
        # Chapter 1: Introduction (10 to 21)
        get_page_10, get_page_11, get_page_12, get_page_13, get_page_14,
        get_page_15, get_page_16, get_page_17, get_page_18, get_page_19,
        get_page_20, get_page_21,
        # Chapter 2: Literature Review (22 to 34)
        get_page_22, get_page_23, get_page_24, get_page_25, get_page_26,
        get_page_27, get_page_28, get_page_29, get_page_30, get_page_31,
        get_page_32, get_page_33, get_page_34,
        # Chapter 3: System Analysis (35 to 46)
        get_page_35, get_page_36, get_page_37, get_page_38, get_page_39,
        get_page_40, get_page_41, get_page_42, get_page_43, get_page_44,
        get_page_45, get_page_46,
        # Chapter 4: System Design (47 to 64)
        get_page_47, get_page_48, get_page_49, get_page_50, get_page_51,
        get_page_52, get_page_53, get_page_54, get_page_55,
        get_page_56, get_page_57, get_page_58, get_page_59, get_page_60,
        get_page_61, get_page_62, get_page_63, get_page_64,
        # Chapter 5: Technologies & Tools Used (65 to 74)
        get_page_65, get_page_66, get_page_67, get_page_68, get_page_69,
        get_page_70, get_page_71, get_page_72, get_page_73, get_page_74,
        # Chapter 6: Implementation (75 to 94)
        get_page_75, get_page_76, get_page_77, get_page_78, get_page_79,
        get_page_80, get_page_81, get_page_82, get_page_83, get_page_84,
        get_page_85, get_page_86, get_page_87, get_page_88, get_page_89,
        get_page_90, get_page_91, get_page_92, get_page_93, get_page_94,
        # Chapter 7: Testing & Results (95 to 110)
        get_page_95, get_page_96, get_page_97, get_page_98, get_page_99,
        get_page_100, get_page_101, get_page_102, get_page_103, get_page_104,
        get_page_105, get_page_106, get_page_107, get_page_108, get_page_109,
        get_page_110,
        # Chapter 8: Conclusion & Future Scope (111 to 116)
        get_page_111, get_page_112, get_page_113, get_page_114, get_page_115,
        get_page_116,
        # References (117 to 120) & Appendices (121 to 126)
        get_page_117, get_page_118, get_page_119, get_page_120,
        get_page_121, get_page_122, get_page_123, get_page_124,
        get_page_125, get_page_126
    ]
    
    total_pages = len(page_getters)
    print(f"[*] Configured {total_pages} page getters.")
    assert total_pages == 126, f"Expected 126 pages, got {total_pages}"
    
    story = []
    for idx, getter in enumerate(page_getters):
        page_num = idx + 1
        page_elements = getter()
        story.extend(page_elements)
        if page_num < total_pages:
            story.append(PageBreak())
            
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"[+] Successfully compiled: {output_filename}")
    
    size_mb = os.path.getsize(output_filename) / (1024 * 1024)
    print(f"[+] Output File Size: {size_mb:.2f} MB")
    
    # Verify with pypdf
    import pypdf
    reader = pypdf.PdfReader(output_filename)
    actual_pages = len(reader.pages)
    print(f"[+] Verified Page Count in PDF: {actual_pages} pages")
    assert actual_pages >= 120, f"Error: Page count {actual_pages} is below 120 minimum requirement!"
    print(f"[+] SUCCESS: Report meets and exceeds the minimum 120-page requirement ({actual_pages} pages).")

if __name__ == "__main__":
    generate_report()
