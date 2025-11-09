"""
Artifact Agent for generating PDF and PowerPoint documents
"""
import os
import logging
from typing import Dict, Any, List
from .base_agent import BaseAgent, AgentResponse
from datetime import datetime

logger = logging.getLogger(__name__)


class ArtifactAgent(BaseAgent):
    """Agent for creating PDF and PowerPoint artifacts"""

    def __init__(self):
        super().__init__("Artifact")
        self.output_dir = "storage/artifacts"
        os.makedirs(self.output_dir, exist_ok=True)

    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate document artifacts

        Args:
            input_data: {
                "artifact_type": str,  # "pdf" or "ppt"
                "content": str or dict,
                "title": str,
                "images": list,  # Optional image paths
                "session_id": str,
            }

        Returns:
            {
                "file_path": str,
                "filename": str,
                "artifact_type": str,
            }
        """
        if not self._validate_input(input_data, ["artifact_type", "content"]):
            return AgentResponse(
                success=False,
                message="Missing required fields",
                agent_name=self.name
            ).to_dict()

        artifact_type = input_data["artifact_type"].lower()
        content = input_data["content"]
        title = input_data.get("title", "Video Analysis Report")
        images = input_data.get("images", [])
        session_id = input_data.get("session_id", "default")

        try:
            logger.info(f"Generating {artifact_type} artifact")

            if artifact_type == "pdf":
                file_path = self._generate_pdf(content, title, images, session_id)
            elif artifact_type in ["ppt", "pptx", "powerpoint"]:
                file_path = self._generate_ppt(content, title, images, session_id)
            else:
                return AgentResponse(
                    success=False,
                    message=f"Unsupported artifact type: {artifact_type}",
                    agent_name=self.name
                ).to_dict()

            filename = os.path.basename(file_path)

            return AgentResponse(
                success=True,
                data={
                    "file_path": file_path,
                    "filename": filename,
                    "artifact_type": artifact_type
                },
                message=f"{artifact_type.upper()} generated successfully",
                confidence=1.0,
                agent_name=self.name
            ).to_dict()

        except Exception as e:
            logger.error(f"Artifact generation failed: {e}")
            return AgentResponse(
                success=False,
                message=f"Artifact error: {str(e)}",
                agent_name=self.name
            ).to_dict()

    def can_handle(self, query: str) -> float:
        """Check if query is related to document generation"""
        artifact_keywords = [
            "pdf", "powerpoint", "ppt", "presentation", "document",
            "report", "export", "download", "create document",
            "generate report", "slide", "deck"
        ]

        query_lower = query.lower()
        for keyword in artifact_keywords:
            if keyword in query_lower:
                return 0.95

        return 0.1

    def get_clarification_questions(self, query: str) -> List[str]:
        """Ask for clarifications on artifact generation"""
        questions = []

        query_lower = query.lower()

        # Check if format is specified
        if "presentation" in query_lower or "slide" in query_lower:
            if "pdf" not in query_lower and "ppt" not in query_lower:
                questions.append("Would you like this as a PowerPoint (PPT) or PDF?")

        # Check if content is specified
        if "report" in query_lower or "document" in query_lower:
            questions.append("Should the document include: (1) Summary only, (2) Summary with visuals, or (3) Full transcript?")

        return questions

    def _generate_pdf(self, content: str, title: str, images: List[str],
                     session_id: str) -> str:
        """Generate PDF document"""
        try:
            from fpdf import FPDF

            pdf = FPDF()
            pdf.add_page()

            # Title
            pdf.set_font("Arial", "B", 16)
            pdf.cell(0, 10, title, ln=True, align="C")
            pdf.ln(10)

            # Metadata
            pdf.set_font("Arial", "I", 10)
            pdf.cell(0, 10, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
            pdf.ln(5)

            # Content
            pdf.set_font("Arial", "", 12)

            # Handle content as string or dict
            if isinstance(content, dict):
                for key, value in content.items():
                    pdf.set_font("Arial", "B", 12)
                    pdf.cell(0, 10, str(key), ln=True)
                    pdf.set_font("Arial", "", 11)
                    pdf.multi_cell(0, 10, str(value))
                    pdf.ln(5)
            else:
                # Split content into lines for proper formatting
                lines = content.split('\n')
                for line in lines:
                    if line.strip().startswith('**') and line.strip().endswith('**'):
                        # Bold headers
                        pdf.set_font("Arial", "B", 12)
                        pdf.cell(0, 10, line.strip().replace('**', ''), ln=True)
                        pdf.set_font("Arial", "", 11)
                    else:
                        pdf.multi_cell(0, 10, line)

            # Add images if provided
            if images:
                pdf.add_page()
                pdf.set_font("Arial", "B", 14)
                pdf.cell(0, 10, "Visual Content", ln=True)
                pdf.ln(5)

                for img_path in images[:3]:  # Limit to 3 images
                    if os.path.exists(img_path):
                        try:
                            pdf.image(img_path, x=10, w=190)
                            pdf.ln(5)
                        except Exception as e:
                            logger.warning(f"Could not add image {img_path}: {e}")

            # Save PDF
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"report_{session_id}_{timestamp}.pdf"
            file_path = os.path.join(self.output_dir, filename)

            pdf.output(file_path)
            logger.info(f"PDF generated: {file_path}")

            return file_path

        except Exception as e:
            logger.error(f"PDF generation error: {e}")
            raise

    def _generate_ppt(self, content: str, title: str, images: List[str],
                     session_id: str) -> str:
        """Generate PowerPoint presentation"""
        try:
            from pptx import Presentation
            from pptx.util import Inches, Pt

            prs = Presentation()
            prs.slide_width = Inches(10)
            prs.slide_height = Inches(7.5)

            # Title slide
            title_slide_layout = prs.slide_layouts[0]
            slide = prs.slides.add_slide(title_slide_layout)
            slide.shapes.title.text = title
            subtitle = slide.placeholders[1]
            subtitle.text = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

            # Content slides
            if isinstance(content, dict):
                for key, value in content.items():
                    self._add_content_slide(prs, str(key), str(value))
            else:
                # Parse content into sections
                sections = content.split('\n\n')
                for section in sections:
                    if section.strip():
                        lines = section.split('\n')
                        section_title = lines[0].replace('**', '').strip()
                        section_content = '\n'.join(lines[1:]) if len(lines) > 1 else ""
                        self._add_content_slide(prs, section_title, section_content)

            # Add images slide if provided
            if images:
                self._add_images_slide(prs, images)

            # Save PowerPoint
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"presentation_{session_id}_{timestamp}.pptx"
            file_path = os.path.join(self.output_dir, filename)

            prs.save(file_path)
            logger.info(f"PowerPoint generated: {file_path}")

            return file_path

        except Exception as e:
            logger.error(f"PowerPoint generation error: {e}")
            raise

    def _add_content_slide(self, prs, title: str, content: str):
        """Add a content slide to presentation"""
        bullet_slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(bullet_slide_layout)

        shapes = slide.shapes
        title_shape = shapes.title
        body_shape = shapes.placeholders[1]

        title_shape.text = title

        text_frame = body_shape.text_frame
        text_frame.text = content

    def _add_images_slide(self, prs, images: List[str]):
        """Add slide with images"""
        blank_slide_layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(blank_slide_layout)

        # Add title
        from pptx.util import Inches
        txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.5))
        tf = txBox.text_frame
        tf.text = "Visual Content"

        # Add images
        y_position = 1.5
        for img_path in images[:2]:  # Limit to 2 images per slide
            if os.path.exists(img_path):
                try:
                    slide.shapes.add_picture(img_path, Inches(1), Inches(y_position),
                                            width=Inches(8))
                    y_position += 3
                except Exception as e:
                    logger.warning(f"Could not add image {img_path}: {e}")
