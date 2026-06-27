import os
import traceback

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER


class PDFReportAgent:

    def generate(self):

        try:

            print("\n========== GENERATING PDF REPORT ==========")

            # Create reports folder if it doesn't exist
            os.makedirs("reports", exist_ok=True)

            pdf_path = "reports/EDA_Report.pdf"

            doc = SimpleDocTemplate(pdf_path)

            styles = getSampleStyleSheet()

            title_style = styles["Title"]
            title_style.alignment = TA_CENTER

            heading_style = styles["Heading2"]

            body_style = styles["BodyText"]

            story = []

            # ============================================
            # Title
            # ============================================

            story.append(
                Paragraph(
                    "AI Exploratory Data Analysis Report",
                    title_style
                )
            )

            story.append(Spacer(1, 20))

            # ============================================
            # Read Markdown Report
            # ============================================

            markdown_file = "reports/report.md"

            if not os.path.exists(markdown_file):
                raise FileNotFoundError(
                    "report.md not found inside reports folder."
                )

            print("Reading report.md...")

            with open(markdown_file, "r", encoding="utf-8") as file:

                for line in file:

                    text = line.strip()

                    if not text:
                        continue

                    # Skip HTML image tags
                    if text.startswith("<img"):
                        continue

                    # Skip HTML line breaks
                    if text.startswith("<br"):
                        continue

                    if text.startswith("##"):

                        text = text.replace("##", "").strip()

                        story.append(
                            Paragraph(text, heading_style)
                        )

                    elif text.startswith("#"):

                        text = text.replace("#", "").strip()

                        story.append(
                            Paragraph(text, title_style)
                        )

                    else:

                        text = (
                            text.replace("*", "")
                                .replace("`", "")
                        )

                        story.append(
                            Paragraph(text, body_style)
                        )
            story.append(Spacer(1, 20))

            # ============================================
            # Add Visualizations
            # ============================================

            print("Adding visualizations...")

            image_files = sorted([
                file
                for file in os.listdir("reports")
                if file.endswith(".png")
            ])

            if len(image_files) == 0:

                story.append(
                    Paragraph(
                        "No visualizations found.",
                        body_style
                    )
                )

            else:

                story.append(
                    Paragraph(
                        "Generated Visualizations",
                        heading_style
                    )
                )

                story.append(Spacer(1, 12))

                for image in image_files:

                    image_path = os.path.join(
                        "reports",
                        image
                    )

                    try:

                        story.append(
                            Paragraph(
                                image.replace(".png", ""),
                                body_style
                            )
                        )

                        img = Image(
                            image_path,
                            width=450,
                            height=280
                        )

                        story.append(img)

                        story.append(Spacer(1, 15))

                    except Exception as img_error:

                        print(
                            f"Skipping image {image}: {img_error}"
                        )

            # ============================================
            # Build PDF
            # ============================================

            print("Building PDF...")

            doc.build(story)

            print("\n✅ PDF Report Generated Successfully!")

            print(f"Saved at: {pdf_path}")

        except Exception as e:

            print("\n❌ PDF Generation Failed!")

            #print(e)
            traceback.print_exc()
