from manim import *

class MultiArmedBandit(Scene):
    def construct(self):
        # ---------------------------------------------------------
        # WHITE BACKGROUND CONFIGURATION
        # ---------------------------------------------------------
        self.camera.background_color = WHITE

        # ---------------------------------------------------------
        # GLOBAL STYLES & SETUP
        # ---------------------------------------------------------
        sl_color = BLUE
        base_text_color = GRAY_E  # Deep off-black for readability
        teacher_color = DARK_BROWN 
        text_scale = 0.55  # Slightly optimized scale for perfect framing
        
        # Main Screen Title
        main_title = Text("Supervised Learning Paradigm", color=base_text_color, weight=BOLD).scale(0.8)
        main_title.to_edge(UP, buff=0.5)
        self.play(Write(main_title))
        self.wait(0.5)
        
        # Center focus point for the single diagram layout
        center_y = UP * 0.6
        
        # ---------------------------------------------------------
        # INSTRUCTIVE FEEDBACK DIAGRAM
        # ---------------------------------------------------------
        # Section Header
        sl_title = Text("INSTRUCTIVE FEEDBACK", color=sl_color, weight=BOLD).scale(0.6)
        sl_title.move_to(center_y + UP * 1.3)
        self.play(FadeIn(sl_title))
        
        # --- FIXED BLOCK: Added width constraint to force text wrapping ---
        sl_desc = Paragraph(
            "• Indicates THE CORRECT action to take, independent of the actual choice.",
            "• Direct instruction allows immediate mathematical error calculation (y - ŷ).",
            "• Feedback acts as an omniscient teacher providing fixed target labels.",
            line_spacing=0.7,
            alignment="left",
            width=11.0  # Forces wrapping inside the camera view edges
        ).scale(text_scale).move_to(DOWN * 1.8)
        sl_desc.set_color(base_text_color)
        
        # Visual diagram elements
        sl_model = Square(side_length=1.2, color=sl_color).move_to(center_y + LEFT * 2.5)
        sl_model_label = Text("Model / Agent", color=sl_color).scale(0.45).next_to(sl_model, DOWN, buff=0.15)
        
        sl_teacher = Triangle(color=teacher_color).scale(0.7).move_to(center_y + RIGHT * 2.5)
        sl_teacher_label = Text("Supervisor (y)", color=teacher_color).scale(0.45).next_to(sl_teacher, DOWN, buff=0.15)
        
        # Prediction Vector (ŷ)
        arrow_pred = Arrow(sl_model.get_right(), sl_teacher.get_left(), color=base_text_color, buff=0.1).shift(UP * 0.2)
        pred_text = MathTex(r"\hat{y}", color=base_text_color).scale(0.7).next_to(arrow_pred, UP, buff=0.05)
        
        # Error Correction / Instructive Feedback Vector (y - ŷ)
        arrow_target = Arrow(sl_teacher.get_left(), sl_model.get_right(), color=teacher_color, buff=0.1).shift(DOWN * 0.2)
        target_text = MathTex(r"y - \hat{y}", color=teacher_color).scale(0.7).next_to(arrow_target, DOWN, buff=0.05)
        
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        self.play(
            FadeIn(sl_model), 
            FadeIn(sl_model_label), 
            FadeIn(sl_teacher), 
            FadeIn(sl_teacher_label)
        )
        self.wait(0.5)
        
        self.play(GrowArrow(arrow_pred), Write(pred_text))
        self.wait(0.5)
        
        self.play(GrowArrow(arrow_target), Write(target_text))
        self.wait(0.5)
        
        # This will now cleanly animate completely inside the margins
        self.play(Write(sl_desc))
        
        self.wait(3)