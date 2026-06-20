from manim import *
import numpy as np


class CompoundingError(Scene):
    def construct(self):
        # ─────────────────────────────────────────────────
        # CONFIGURATION
        # ─────────────────────────────────────────────────
        self.camera.background_color = WHITE
        TEXT_COLOR = GRAY_E
        ACCENT = "#4f46e5"      # Indigo
        SAFE_COLOR = "#22c55e"  # Green
        WARN_COLOR = "#f59e0b"  # Amber
        DANGER_COLOR = "#ef4444" # Red
        ROAD_COLOR = "#cbd5e1"
        DITCH_COLOR = "#fecaca"

        # ─────────────────────────────────────────────────
        # PHASE 1: TITLE
        # ─────────────────────────────────────────────────
        title = Text(
            "Why Supervised Learning Fails",
            font_size=42, color=TEXT_COLOR, weight=BOLD
        )
        subtitle = Text(
            "The Compounding Error Problem",
            font_size=24, color=ACCENT, weight=BOLD
        )
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=0.8)
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ─────────────────────────────────────────────────
        # PHASE 2: THE TRAINING DATA
        # ─────────────────────────────────────────────────
        phase_title = Text(
            "Step 1: The Training Data",
            font_size=30, color=ACCENT, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase_title), run_time=0.8)

        # Build the road (top-down view, vertical)
        road_width = 3.0
        road_height = 5.0
        road = Rectangle(
            width=road_width, height=road_height,
            fill_color=ROAD_COLOR, fill_opacity=0.4,
            stroke_color=GRAY_C, stroke_width=2
        ).shift(LEFT * 2.5)

        # Ditch zones (red edges)
        ditch_left = Rectangle(
            width=0.4, height=road_height,
            fill_color=DITCH_COLOR, fill_opacity=0.5,
            stroke_width=0
        ).align_to(road, LEFT).align_to(road, UP)
        ditch_right = ditch_left.copy().align_to(road, RIGHT)

        # Safe center zone (green)
        safe_zone = Rectangle(
            width=0.8, height=road_height,
            fill_color=SAFE_COLOR, fill_opacity=0.12,
            stroke_width=0
        ).move_to(road.get_center())

        # Center dashed line
        dashes = VGroup()
        for i in range(12):
            y = road.get_top()[1] - 0.25 - i * 0.42
            dash = Line(
                start=[road.get_center()[0], y + 0.15, 0],
                end=[road.get_center()[0], y - 0.15, 0],
                stroke_color=GRAY_B, stroke_width=2
            )
            dashes.add(dash)

        # Zone labels
        label_safe = Text("Training\nData Zone", font_size=11, color=SAFE_COLOR, weight=BOLD)
        label_safe.move_to(road.get_center()).shift(UP * 2.8)
        label_ditch_l = Text("DITCH", font_size=10, color=DANGER_COLOR, weight=BOLD)
        label_ditch_l.next_to(road, LEFT, buff=0.15)
        label_ditch_r = Text("DITCH", font_size=10, color=DANGER_COLOR, weight=BOLD)
        label_ditch_r.next_to(road, RIGHT, buff=0.15)

        road_group = VGroup(road, ditch_left, ditch_right, safe_zone, dashes)
        label_group = VGroup(label_safe, label_ditch_l, label_ditch_r)

        self.play(FadeIn(road_group), run_time=0.8)
        self.play(FadeIn(label_group), run_time=0.5)

        # Human driver car (perfectly centered)
        car = RoundedRectangle(
            width=0.5, height=0.9, corner_radius=0.1,
            fill_color=ACCENT, fill_opacity=1,
            stroke_color=WHITE, stroke_width=1.5
        )
        car.move_to(road.get_center()).shift(DOWN * 1.5)
        car_label = Text("🚗", font_size=14).move_to(car)

        # Steering indicator
        steer_text = Text(
            "Steering: 0°", font_size=16, color=SAFE_COLOR, weight=BOLD
        ).next_to(car, RIGHT, buff=0.6)

        self.play(FadeIn(car), FadeIn(car_label), run_time=0.6)
        self.play(Write(steer_text), run_time=0.5)

        # Right side: Dataset explanation
        dataset_box = RoundedRectangle(
            width=4.5, height=4.5, corner_radius=0.2,
            fill_color="#f8fafc", fill_opacity=1,
            stroke_color=GRAY_C, stroke_width=1.5
        ).shift(RIGHT * 3.5)

        dataset_title = Text(
            "Human Driver Dataset", font_size=18,
            color=TEXT_COLOR, weight=BOLD
        ).move_to(dataset_box.get_top() + DOWN * 0.4)

        # Dataset entries
        entries = VGroup()
        data_rows = [
            ("Image #1", "Centered", "0°"),
            ("Image #2", "Centered", "0°"),
            ("Image #3", "Centered", "0°"),
            ("...", "...", "..."),
            ("Image #9999", "Centered", "0°"),
            ("Image #10000", "Centered", "0°"),
        ]
        for i, (img, pos, angle) in enumerate(data_rows):
            row = Text(
                f"  {img}    {pos}    {angle}",
                font_size=13, color=TEXT_COLOR,
                font="JetBrains Mono"
            )
            entries.add(row)
        entries.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        entries.move_to(dataset_box.get_center() + DOWN * 0.15)

        # Header
        header = Text(
            "  Frame         Position    Steer",
            font_size=12, color=GRAY_B, weight=BOLD,
            font="JetBrains Mono"
        )
        header.next_to(entries, UP, buff=0.25).align_to(entries, LEFT)

        # Key insight text
        insight = Text(
            "⚠ Every single frame: perfectly centered!",
            font_size=13, color=WARN_COLOR, weight=BOLD
        )
        insight.move_to(dataset_box.get_bottom() + UP * 0.4)

        self.play(FadeIn(dataset_box), run_time=0.5)
        self.play(Write(dataset_title), run_time=0.5)
        self.play(Write(header), run_time=0.4)
        for entry in entries:
            self.play(FadeIn(entry, shift=RIGHT * 0.1), run_time=0.15)
        self.play(Write(insight), run_time=0.6)
        self.wait(2)

        # ─────────────────────────────────────────────────
        # PHASE 2.5: WHY 1° INSTEAD OF 0°?
        # ─────────────────────────────────────────────────
        self.play(
            FadeOut(dataset_box), FadeOut(dataset_title),
            FadeOut(header), FadeOut(entries), FadeOut(insight),
            FadeOut(phase_title),
            FadeOut(road_group), FadeOut(label_group),
            FadeOut(car), FadeOut(car_label), FadeOut(steer_text),
            run_time=0.6
        )

        why_title = Text(
            "But Wait — Why 1° Instead of 0°?",
            font_size=30, color=ACCENT, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(why_title), run_time=0.8)

        # The question
        question = Text(
            "If every training label was 0°, why doesn't the AI output exactly 0°?",
            font_size=16, color=TEXT_COLOR
        ).next_to(why_title, DOWN, buff=0.5)
        self.play(Write(question), run_time=1)
        self.wait(1)

        # ── Reason 1: Model learns approximation ──
        r1_box = RoundedRectangle(
            width=12, height=1.4, corner_radius=0.15,
            fill_color="#eef2ff", fill_opacity=1,
            stroke_color=ACCENT, stroke_width=1.5
        ).shift(UP * 0.5)

        r1_num = Text("1", font_size=20, color=WHITE, weight=BOLD)
        r1_circle = Circle(radius=0.2, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        r1_circle.move_to(r1_box.get_left() + RIGHT * 0.5)
        r1_num.move_to(r1_circle)

        r1_title = Text(
            "The model learns an approximation, not a copy",
            font_size=15, color=ACCENT, weight=BOLD
        ).next_to(r1_circle, RIGHT, buff=0.3)

        r1_desc = Text(
            "Neural network weights are found via gradient descent — close to perfect, but never exact.",
            font_size=12, color=TEXT_COLOR
        ).next_to(r1_title, DOWN, buff=0.15, aligned_edge=LEFT)

        self.play(FadeIn(r1_box), FadeIn(r1_circle), FadeIn(r1_num), run_time=0.4)
        self.play(Write(r1_title), run_time=0.6)
        self.play(FadeIn(r1_desc), run_time=0.5)

        # Show the approximation visually: target vs output
        target_eq = MathTex(
            r"\text{Target: } 0.000000°", font_size=28, color=SAFE_COLOR
        ).shift(UP * 0.5 + RIGHT * 3.5)
        output_eq = MathTex(
            r"\text{Output: } 0.000000° \pm \varepsilon",
            font_size=28, color=WARN_COLOR
        ).next_to(target_eq, DOWN, buff=0.2)

        # ── Reason 2: Test images differ ──
        r2_box = RoundedRectangle(
            width=12, height=1.4, corner_radius=0.15,
            fill_color="#fefce8", fill_opacity=1,
            stroke_color=WARN_COLOR, stroke_width=1.5
        ).shift(DOWN * 1.1)

        r2_num = Text("2", font_size=20, color=WHITE, weight=BOLD)
        r2_circle = Circle(radius=0.2, fill_color=WARN_COLOR, fill_opacity=1, stroke_width=0)
        r2_circle.move_to(r2_box.get_left() + RIGHT * 0.5)
        r2_num.move_to(r2_circle)

        r2_title = Text(
            "Test images are never identical to training images",
            font_size=15, color=WARN_COLOR, weight=BOLD
        ).next_to(r2_circle, RIGHT, buff=0.3)

        r2_desc = Text(
            "Different lighting, shadows, sensor noise — similar images, not the SAME images.",
            font_size=12, color=TEXT_COLOR
        ).next_to(r2_title, DOWN, buff=0.15, aligned_edge=LEFT)

        self.play(FadeIn(r2_box), FadeIn(r2_circle), FadeIn(r2_num), run_time=0.4)
        self.play(Write(r2_title), run_time=0.6)
        self.play(FadeIn(r2_desc), run_time=0.5)

        # ── Reason 3: Irreducible error ──
        r3_box = RoundedRectangle(
            width=12, height=1.4, corner_radius=0.15,
            fill_color="#fef2f2", fill_opacity=1,
            stroke_color=DANGER_COLOR, stroke_width=1.5
        ).shift(DOWN * 2.7)

        r3_num = Text("3", font_size=20, color=WHITE, weight=BOLD)
        r3_circle = Circle(radius=0.2, fill_color=DANGER_COLOR, fill_opacity=1, stroke_width=0)
        r3_circle.move_to(r3_box.get_left() + RIGHT * 0.5)
        r3_num.move_to(r3_circle)

        r3_title = Text(
            'This is called "Irreducible Error" (ε)',
            font_size=15, color=DANGER_COLOR, weight=BOLD
        ).next_to(r3_circle, RIGHT, buff=0.3)

        r3_desc = Text(
            "Every model has statistical noise. It cannot be eliminated — even with a perfect model.",
            font_size=12, color=TEXT_COLOR
        ).next_to(r3_title, DOWN, buff=0.15, aligned_edge=LEFT)

        self.play(FadeIn(r3_box), FadeIn(r3_circle), FadeIn(r3_num), run_time=0.4)
        self.play(Write(r3_title), run_time=0.6)
        self.play(FadeIn(r3_desc), run_time=0.5)
        self.wait(1.5)

        # ── The Key Insight ──
        self.play(
            FadeOut(r1_box), FadeOut(r1_circle), FadeOut(r1_num),
            FadeOut(r1_title), FadeOut(r1_desc),
            FadeOut(r2_box), FadeOut(r2_circle), FadeOut(r2_num),
            FadeOut(r2_title), FadeOut(r2_desc),
            FadeOut(r3_box), FadeOut(r3_circle), FadeOut(r3_num),
            FadeOut(r3_title), FadeOut(r3_desc),
            FadeOut(question),
            run_time=0.5
        )

        # Error decomposition table
        table_title = Text(
            "Three Sources of Prediction Error",
            font_size=20, color=TEXT_COLOR, weight=BOLD
        ).shift(UP * 1.8)
        self.play(Write(table_title), run_time=0.6)

        # Table rows
        headers = ["Error Type", "Can We Fix It?", "Description"]
        rows = [
            ["Bias", "Yes (better model)", "Systematic mistakes"],
            ["Variance", "Yes (more data)", "Sensitivity to training data"],
            ["Irreducible (ε)", "NO", "Statistical noise in every prediction"],
        ]
        row_colors = [ACCENT, WARN_COLOR, DANGER_COLOR]

        # Build table manually for styling control
        col_x = [-3.5, -0.3, 3.0]
        header_y = 1.0

        for j, h in enumerate(headers):
            ht = Text(h, font_size=14, color=GRAY_B, weight=BOLD)
            ht.move_to([col_x[j], header_y, 0])
            self.play(FadeIn(ht), run_time=0.15)

        # Separator line
        sep = Line([-5.5, header_y - 0.2, 0], [5.5, header_y - 0.2, 0],
                    stroke_color=GRAY_C, stroke_width=1)
        self.play(Create(sep), run_time=0.2)

        for i, (row, color) in enumerate(zip(rows, row_colors)):
            y = header_y - 0.6 - i * 0.55
            for j, cell in enumerate(row):
                weight = BOLD if j == 0 or (i == 2 and j == 1) else NORMAL
                cell_color = color if j == 0 else (DANGER_COLOR if i == 2 and j == 1 else TEXT_COLOR)
                ct = Text(cell, font_size=13, color=cell_color, weight=weight)
                ct.move_to([col_x[j], y, 0])
                self.play(FadeIn(ct), run_time=0.1)

        self.wait(1)

        # Highlight the key row
        highlight_rect = RoundedRectangle(
            width=11.5, height=0.5, corner_radius=0.1,
            stroke_color=DANGER_COLOR, stroke_width=2.5,
            fill_color=DANGER_COLOR, fill_opacity=0.08
        ).move_to([0, header_y - 0.6 - 2 * 0.55, 0])
        self.play(Create(highlight_rect), run_time=0.5)

        # Bottom key insight
        key_insight = Paragraph(
            "The 1° error is normal — EVERY model has it.",
            "The real problem: supervised learning has NO recovery training!",
            font_size=16, color=TEXT_COLOR,
            line_spacing=0.8, alignment="center", weight=BOLD
        ).shift(DOWN * 2.2)

        # Color the second line differently
        self.play(Write(key_insight), run_time=1.2)
        self.wait(2.5)

        # ─────────────────────────────────────────────────
        # Transition: Clear everything and rebuild road for Phase 3
        # ─────────────────────────────────────────────────
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.6
        )

        # Rebuild road and car for the crash sequence
        road = Rectangle(
            width=road_width, height=road_height,
            fill_color=ROAD_COLOR, fill_opacity=0.4,
            stroke_color=GRAY_C, stroke_width=2
        ).shift(LEFT * 2.5)

        ditch_left = Rectangle(
            width=0.4, height=road_height,
            fill_color=DITCH_COLOR, fill_opacity=0.5,
            stroke_width=0
        ).align_to(road, LEFT).align_to(road, UP)
        ditch_right = ditch_left.copy().align_to(road, RIGHT)

        safe_zone = Rectangle(
            width=0.8, height=road_height,
            fill_color=SAFE_COLOR, fill_opacity=0.12,
            stroke_width=0
        ).move_to(road.get_center())

        dashes = VGroup()
        for i in range(12):
            y = road.get_top()[1] - 0.25 - i * 0.42
            dash = Line(
                start=[road.get_center()[0], y + 0.15, 0],
                end=[road.get_center()[0], y - 0.15, 0],
                stroke_color=GRAY_B, stroke_width=2
            )
            dashes.add(dash)

        label_safe = Text("Training\nData Zone", font_size=11, color=SAFE_COLOR, weight=BOLD)
        label_safe.move_to(road.get_center()).shift(UP * 2.8)
        label_ditch_l = Text("DITCH", font_size=10, color=DANGER_COLOR, weight=BOLD)
        label_ditch_l.next_to(road, LEFT, buff=0.15)
        label_ditch_r = Text("DITCH", font_size=10, color=DANGER_COLOR, weight=BOLD)
        label_ditch_r.next_to(road, RIGHT, buff=0.15)

        road_group = VGroup(road, ditch_left, ditch_right, safe_zone, dashes)
        label_group = VGroup(label_safe, label_ditch_l, label_ditch_r)

        car = RoundedRectangle(
            width=0.5, height=0.9, corner_radius=0.1,
            fill_color=ACCENT, fill_opacity=1,
            stroke_color=WHITE, stroke_width=1.5
        )
        car.move_to(road.get_center()).shift(DOWN * 1.5)
        car_label = Text("🚗", font_size=14).move_to(car)

        steer_text = Text(
            "Steering: 0°", font_size=16, color=SAFE_COLOR, weight=BOLD
        ).next_to(car, RIGHT, buff=0.6)

        self.play(
            FadeIn(road_group), FadeIn(label_group),
            FadeIn(car), FadeIn(car_label), FadeIn(steer_text),
            run_time=0.6
        )

        # ─────────────────────────────────────────────────
        # PHASE 3: AI TAKES CONTROL
        # ─────────────────────────────────────────────────

        phase2_title = Text(
            "Step 2: AI Takes Control",
            font_size=30, color=DANGER_COLOR, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase2_title), run_time=0.8)

        # Right side: step-by-step narration panel
        narration_box = RoundedRectangle(
            width=4.5, height=4.5, corner_radius=0.2,
            fill_color="#f8fafc", fill_opacity=1,
            stroke_color=GRAY_C, stroke_width=1.5
        ).shift(RIGHT * 3.5)
        self.play(FadeIn(narration_box), run_time=0.4)

        # ── TIME STEP 1 ──
        step1_title = Text(
            "Time Step 1", font_size=18,
            color=ACCENT, weight=BOLD
        ).move_to(narration_box.get_top() + DOWN * 0.4)

        step1_text = Paragraph(
            "The AI looks at the road.",
            "It makes a tiny, normal",
            "statistical mistake —",
            "it turns 1° to the LEFT",
            "instead of 0°.",
            font_size=14, color=TEXT_COLOR,
            line_spacing=0.8, alignment="left"
        ).move_to(narration_box.get_center() + UP * 0.2)

        step1_verdict = Text(
            "This error is totally normal!",
            font_size=13, color=SAFE_COLOR, weight=BOLD
        ).move_to(narration_box.get_bottom() + UP * 0.6)

        self.play(Write(step1_title), run_time=0.5)
        self.play(Write(step1_text), run_time=1.2)

        # Animate car turning 1° — tiny shift left
        new_steer = Text(
            "Steering: 1°", font_size=16, color=WARN_COLOR, weight=BOLD
        ).next_to(car, RIGHT, buff=0.6)

        self.play(
            car.animate.shift(LEFT * 0.15).rotate(1 * DEGREES),
            Transform(steer_text, new_steer),
            run_time=1.0
        )
        self.play(Write(step1_verdict), run_time=0.5)
        self.wait(1.5)

        # ── TIME STEP 2 ──
        self.play(
            FadeOut(step1_title), FadeOut(step1_text), FadeOut(step1_verdict),
            run_time=0.4
        )

        step2_title = Text(
            "Time Step 2", font_size=18,
            color=WARN_COLOR, weight=BOLD
        ).move_to(narration_box.get_top() + DOWN * 0.4)

        step2_text = Paragraph(
            "Because of that 1° turn,",
            "the car drifted slightly",
            "toward the left curb.",
            "",
            "The camera now sees a",
            "NEW, off-center image.",
            font_size=14, color=TEXT_COLOR,
            line_spacing=0.8, alignment="left"
        ).move_to(narration_box.get_center() + UP * 0.1)

        step2_crisis = Text(
            "⚠ This image was NEVER in\nthe training dataset!",
            font_size=14, color=DANGER_COLOR, weight=BOLD
        ).move_to(narration_box.get_bottom() + UP * 0.55)

        self.play(Write(step2_title), run_time=0.5)
        self.play(Write(step2_text), run_time=1.2)

        # Animate further drift
        new_steer2 = Text(
            "Steering: 3°", font_size=16, color=WARN_COLOR, weight=BOLD
        ).next_to(car, RIGHT, buff=0.6).shift(LEFT * 0.3)

        self.play(
            car.animate.shift(LEFT * 0.35).rotate(2 * DEGREES),
            Transform(steer_text, new_steer2),
            run_time=1.0
        )

        # Flash the "unknown zone" indicator
        unknown_highlight = Rectangle(
            width=0.6, height=0.6,
            stroke_color=WARN_COLOR, stroke_width=3,
            fill_color=WARN_COLOR, fill_opacity=0.15
        ).move_to(car)

        self.play(
            Write(step2_crisis),
            FadeIn(unknown_highlight),
            run_time=0.8
        )
        self.play(
            unknown_highlight.animate.set_opacity(0),
            run_time=0.8
        )
        self.wait(1.5)

        # ── TIME STEP 3: THE CRISIS ──
        self.play(
            FadeOut(step2_title), FadeOut(step2_text), FadeOut(step2_crisis),
            FadeOut(unknown_highlight),
            run_time=0.4
        )

        step3_title = Text(
            "THE CRISIS", font_size=20,
            color=DANGER_COLOR, weight=BOLD
        ).move_to(narration_box.get_top() + DOWN * 0.4)

        step3_text = Paragraph(
            "The off-center image was",
            "NEVER in the human dataset",
            "(the human never drifted!).",
            "",
            "The AI has absolutely NO",
            "IDEA what to do. It panics,",
            "makes another random guess,",
            "turns MORE to the left...",
            font_size=13, color=TEXT_COLOR,
            line_spacing=0.75, alignment="left"
        ).move_to(narration_box.get_center() + UP * 0.05)

        self.play(Write(step3_title), run_time=0.5)
        self.play(Write(step3_text), run_time=1.5)

        # Animate rapid drift → crash sequence
        crash_steers = [8, 15, 25]
        for i, angle in enumerate(crash_steers):
            new_s = Text(
                f"Steering: {angle}°", font_size=16,
                color=DANGER_COLOR, weight=BOLD
            ).next_to(car, RIGHT, buff=0.6).shift(LEFT * (0.3 + i * 0.25))
            self.play(
                car.animate.shift(LEFT * (0.2 + i * 0.15)).rotate(3 * DEGREES),
                Transform(steer_text, new_s),
                run_time=0.5
            )

        # CRASH!
        crash_text = Text(
            "💥 CRASHED!", font_size=28,
            color=DANGER_COLOR, weight=BOLD
        ).move_to(car).shift(UP * 0.8)

        crash_flash = Rectangle(
            width=road_width + 1, height=road_height + 0.5,
            fill_color=DANGER_COLOR, fill_opacity=0.2,
            stroke_width=0
        ).move_to(road)

        self.play(
            FadeIn(crash_flash),
            car.animate.set_fill(DANGER_COLOR),
            Write(crash_text),
            run_time=0.6
        )
        self.play(FadeOut(crash_flash), run_time=0.5)
        self.wait(2)

        # ─────────────────────────────────────────────────
        # PHASE 4: ERROR GRAPH
        # ─────────────────────────────────────────────────
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.8
        )

        phase3_title = Text(
            "The Compounding Error — Visualized",
            font_size=28, color=ACCENT, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase3_title), run_time=0.8)

        # Axes
        ax = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 50, 10],
            x_length=8, y_length=4.5,
            axis_config={"color": GRAY_C, "stroke_width": 2},
            tips=False
        ).shift(DOWN * 0.3)
        x_label = ax.get_x_axis_label(
            Text("Time Step", font_size=16, color=TEXT_COLOR),
            direction=DOWN
        )
        y_label = ax.get_y_axis_label(
            Text("Steering Error (°)", font_size=16, color=TEXT_COLOR),
            direction=LEFT
        ).shift(LEFT * 0.3)

        self.play(Create(ax), Write(x_label), Write(y_label), run_time=1)

        # Safe threshold line
        threshold_y = 15
        threshold_line = DashedLine(
            ax.c2p(0, threshold_y), ax.c2p(10, threshold_y),
            color=DANGER_COLOR, stroke_width=2, dash_length=0.15
        )
        threshold_label = Text(
            "Road Edge (crash threshold)",
            font_size=12, color=DANGER_COLOR, weight=BOLD
        ).next_to(threshold_line, RIGHT, buff=0.2).shift(LEFT*0.3 + UP * 0.15)

        # Safe zone fill
        safe_fill = ax.get_area(
            ax.plot(lambda x: threshold_y, x_range=[0, 10]),
            x_range=[0, 10],
            color=SAFE_COLOR, opacity=0.08
        )
        self.play(FadeIn(safe_fill), Create(threshold_line), Write(threshold_label), run_time=0.8)

        # Plot the exponential error curve step by step
        init_err = 1.0
        grow = 1.35
        errors = [init_err * (grow ** t) for t in range(11)]

        dots = VGroup()
        lines = VGroup()
        for t in range(11):
            err = errors[t]
            color = SAFE_COLOR if err < 5 else (WARN_COLOR if err < threshold_y else DANGER_COLOR)
            dot = Dot(ax.c2p(t, min(err, 50)), color=color, radius=0.08)
            dots.add(dot)
            if t > 0:
                prev_err = errors[t - 1]
                line = Line(
                    ax.c2p(t - 1, min(prev_err, 50)),
                    ax.c2p(t, min(err, 50)),
                    color=color, stroke_width=3
                )
                lines.add(line)

        # Animate dots and lines appearing step by step
        for i in range(11):
            anims = [FadeIn(dots[i], scale=1.5)]
            if i > 0:
                anims.append(Create(lines[i - 1]))
            # Add step labels for key moments
            if i == 1:
                label = Text("Tiny 1° error", font_size=11, color=SAFE_COLOR).next_to(dots[i], UP, buff=0.15)
                anims.append(FadeIn(label))
            elif i == 3:
                label = Text("Growing...", font_size=11, color=WARN_COLOR).next_to(dots[i], UP, buff=0.15)
                anims.append(FadeIn(label))
            elif i == 6:
                label = Text("OUT OF CONTROL", font_size=11, color=DANGER_COLOR, weight=BOLD)
                label.next_to(dots[i], UR, buff=0.1)
                anims.append(FadeIn(label))
            self.play(*anims, run_time=0.35)

        # Crash point annotation
        crash_step = None
        for t, err in enumerate(errors):
            if err >= threshold_y:
                crash_step = t
                break
        if crash_step:
            crash_arrow = Arrow(
                ax.c2p(crash_step, threshold_y + 8),
                ax.c2p(crash_step, threshold_y + 1),
                color=DANGER_COLOR, stroke_width=3, buff=0.05
            )
            crash_label = Text(
                "💥 CRASH", font_size=16,
                color=DANGER_COLOR, weight=BOLD
            ).next_to(crash_arrow, UP, buff=0.1)
            self.play(GrowArrow(crash_arrow), Write(crash_label), run_time=0.6)

        self.wait(2)

        # ─────────────────────────────────────────────────
        # PHASE 5: COVARIATE SHIFT EXPLANATION
        # ─────────────────────────────────────────────────
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=0.8
        )

        final_title = Text(
            "This is Covariate Shift",
            font_size=36, color=ACCENT, weight=BOLD
        ).to_edge(UP, buff=0.6)
        self.play(Write(final_title), run_time=0.8)

        # The core explanation as a visual diagram
        # Training distribution vs Test distribution
        train_box = RoundedRectangle(
            width=4.5, height=2.2, corner_radius=0.2,
            fill_color="#ecfdf5", fill_opacity=1,
            stroke_color=SAFE_COLOR, stroke_width=2
        ).shift(LEFT * 3 + UP * 0.5)

        train_title = Text(
            "Training Distribution", font_size=16,
            color=SAFE_COLOR, weight=BOLD
        ).move_to(train_box.get_top() + DOWN * 0.35)

        train_content = Paragraph(
            "P_train(x) = centered images",
            "Car always in middle of lane",
            "Steering always = 0°",
            font_size=12, color=TEXT_COLOR,
            line_spacing=0.8, alignment="left"
        ).move_to(train_box.get_center() + DOWN * 0.15)

        test_box = RoundedRectangle(
            width=4.5, height=2.2, corner_radius=0.2,
            fill_color="#fef2f2", fill_opacity=1,
            stroke_color=DANGER_COLOR, stroke_width=2
        ).shift(RIGHT * 3 + UP * 0.5)

        test_title = Text(
            "Test Distribution", font_size=16,
            color=DANGER_COLOR, weight=BOLD
        ).move_to(test_box.get_top() + DOWN * 0.35)

        test_content = Paragraph(
            "P_test(x) = off-center images",
            "Car drifting to the side",
            "AI's own errors shift the data!",
            font_size=12, color=TEXT_COLOR,
            line_spacing=0.8, alignment="left"
        ).move_to(test_box.get_center() + DOWN * 0.15)

        # ≠ symbol between them
        neq = MathTex(r"\neq", font_size=48, color=DANGER_COLOR)
        neq.move_to((train_box.get_right() + test_box.get_left()) / 2 + UP * 0.5)

        self.play(FadeIn(train_box), Write(train_title), Write(train_content), run_time=1)
        self.play(FadeIn(test_box), Write(test_title), Write(test_content), run_time=1)
        self.play(Write(neq), run_time=0.5)

        # Bottom: the key insight
        key_box = RoundedRectangle(
            width=10, height=1.6, corner_radius=0.2,
            fill_color="#fefce8", fill_opacity=1,
            stroke_color=WARN_COLOR, stroke_width=2
        ).shift(DOWN * 2)

        key_text = Paragraph(
            "A tiny mistake at the beginning alters the future data the model receives,",
            "pushing it into unfamiliar territory where its training is completely useless.",
            font_size=14, color=TEXT_COLOR,
            line_spacing=0.8, alignment="center"
        ).move_to(key_box.get_center())

        self.play(FadeIn(key_box), Write(key_text), run_time=1.2)
        self.wait(3)

        # Final fade
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.5)
