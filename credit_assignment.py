from manim import *
import numpy as np


class CreditAssignment(Scene):
    def construct(self):
        # ─────────────────────────────────────────────────
        # CONFIGURATION
        # ─────────────────────────────────────────────────
        self.camera.background_color = WHITE
        TEXT_COLOR = GRAY_E
        ACCENT = "#4f46e5"       # Indigo
        SAFE_COLOR = "#22c55e"   # Green
        WARN_COLOR = "#f59e0b"   # Amber
        DANGER_COLOR = "#ef4444" # Red
        RL_COLOR = "#8b5cf6"     # Purple for RL
        SL_COLOR = "#3b82f6"     # Blue for SL
        CHESS_DARK = "#b58863"
        CHESS_LIGHT = "#f0d9b5"

        # ─────────────────────────────────────────────────
        # PHASE 1: TITLE
        # ─────────────────────────────────────────────────
        title = Text(
            "The Credit Assignment Problem",
            font_size=42, color=TEXT_COLOR, weight=BOLD
        )
        subtitle = Text(
            "Why Supervised Learning Can't Handle Delayed Rewards",
            font_size=22, color=ACCENT, weight=BOLD
        )
        subtitle.next_to(title, DOWN, buff=0.3)

        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=0.8)
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ─────────────────────────────────────────────────
        # PHASE 2: THE CHESS SCENARIO SETUP
        # ─────────────────────────────────────────────────
        phase_title = Text(
            "Step 1: The Chess Problem",
            font_size=30, color=ACCENT, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase_title), run_time=0.8)

        # Build a mini chess board (4x4 for visual simplicity)
        board_size = 4
        cell_size = 0.55
        board = VGroup()
        board_origin = LEFT * 3 + DOWN * 0.3

        for row in range(board_size):
            for col in range(board_size):
                color = CHESS_LIGHT if (row + col) % 2 == 0 else CHESS_DARK
                cell = Square(
                    side_length=cell_size,
                    fill_color=color, fill_opacity=1,
                    stroke_color=GRAY_C, stroke_width=0.5
                )
                cell.move_to(
                    board_origin +
                    RIGHT * col * cell_size +
                    UP * row * cell_size
                )
                board.add(cell)

        # Board border
        board_border = Square(
            side_length=cell_size * board_size,
            stroke_color=GRAY_E, stroke_width=2
        ).move_to(board.get_center())

        # Chess pieces (text-based)
        white_king = Text("♔", font_size=24, color=GRAY_E)
        white_king.move_to(board_origin + RIGHT * 0 * cell_size + UP * 0 * cell_size)
        white_pawn = Text("♙", font_size=24, color=GRAY_E)
        white_pawn.move_to(board_origin + RIGHT * 2 * cell_size + UP * 1 * cell_size)

        black_king = Text("♚", font_size=24, color=BLACK)
        black_king.move_to(board_origin + RIGHT * 3 * cell_size + UP * 3 * cell_size)
        black_queen = Text("♛", font_size=24, color=BLACK)
        black_queen.move_to(board_origin + RIGHT * 1 * cell_size + UP * 2 * cell_size)

        pieces = VGroup(white_king, white_pawn, black_king, black_queen)

        self.play(FadeIn(board), FadeIn(board_border), run_time=0.6)
        self.play(FadeIn(pieces), run_time=0.5)

        # Right side: The problem statement
        problem_box = RoundedRectangle(
            width=5.5, height=4.5, corner_radius=0.2,
            fill_color="#f8fafc", fill_opacity=1,
            stroke_color=GRAY_C, stroke_width=1.5
        ).shift(RIGHT * 3 + DOWN * 0.2)

        problem_title = Text(
            "The Question", font_size=20,
            color=TEXT_COLOR, weight=BOLD
        ).move_to(problem_box.get_top() + DOWN * 0.4)

        problem_text = Paragraph(
            "At this board position,",
            "what is the CORRECT move?",
            "",
            "Supervised learning needs",
            "a label: the RIGHT answer.",
            "",
            "But in chess, the 'right'",
            "move depends on what",
            "happens 20 MOVES LATER.",
            font_size=14, color=TEXT_COLOR,
            line_spacing=0.75, alignment="left"
        ).move_to(problem_box.get_center() + DOWN * 0.1)

        self.play(FadeIn(problem_box), run_time=0.4)
        self.play(Write(problem_title), run_time=0.5)
        self.play(Write(problem_text), run_time=1.5)
        self.wait(2)

        # ─────────────────────────────────────────────────
        # PHASE 3: THE TIMELINE — A MOVE THAT LOOKS BAD
        # ─────────────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.6)

        phase3_title = Text(
            "Step 2: A Move That Looks Bad Now...",
            font_size=28, color=WARN_COLOR, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase3_title), run_time=0.8)

        # Timeline visualization
        timeline_y = UP * 0.8
        timeline = Line(
            LEFT * 6 + timeline_y,
            RIGHT * 6 + timeline_y,
            stroke_color=GRAY_C, stroke_width=3
        )
        self.play(Create(timeline), run_time=0.6)

        # Move nodes on the timeline
        move_data = [
            ("Move 3", "Sacrifice\nQueen ♛", DANGER_COLOR, -4.5),
            ("Move 8", "Develop\nKnight", GRAY_C, -1.5),
            ("Move 14", "Push\nPawn", GRAY_C, 1.5),
            ("Move 23", "Checkmate\n♔ WIN!", SAFE_COLOR, 4.5),
        ]

        nodes = VGroup()
        node_labels = VGroup()
        node_descs = VGroup()

        for label, desc, color, x_pos in move_data:
            dot = Dot(
                point=[x_pos, timeline_y[1], 0],
                color=color, radius=0.12
            )
            label_text = Text(
                label, font_size=12, color=color, weight=BOLD
            ).next_to(dot, UP, buff=0.2)
            desc_text = Text(
                desc, font_size=11, color=TEXT_COLOR
            ).next_to(dot, DOWN, buff=0.2)
            nodes.add(dot)
            node_labels.add(label_text)
            node_descs.add(desc_text)

        # Animate nodes appearing
        for i in range(4):
            self.play(
                FadeIn(nodes[i], scale=1.5),
                FadeIn(node_labels[i]),
                FadeIn(node_descs[i]),
                run_time=0.4
            )

        # Connecting arrows between nodes
        for i in range(3):
            arrow = Arrow(
                nodes[i].get_right(), nodes[i + 1].get_left(),
                color=GRAY_C, stroke_width=1.5, buff=0.15,
                max_tip_length_to_length_ratio=0.15
            )
            self.play(GrowArrow(arrow), run_time=0.3)

        self.wait(1)

        # Highlight the sacrifice move with a question
        highlight = Circle(
            radius=0.3, stroke_color=DANGER_COLOR,
            stroke_width=3, fill_opacity=0
        ).move_to(nodes[0])

        bad_label = Text(
            "Looks TERRIBLE!",
            font_size=16, color=DANGER_COLOR, weight=BOLD
        ).next_to(highlight, DOWN, buff=0.6)

        self.play(Create(highlight), Write(bad_label), run_time=0.6)
        self.wait(0.5)

        # Draw the long-range connection
        curved_arrow = CurvedArrow(
            nodes[0].get_center() + DOWN * 0.5,
            nodes[3].get_center() + DOWN * 0.5,
            angle=-TAU / 4,
            color=SAFE_COLOR, stroke_width=2.5
        )
        connection_label = Text(
            "...but it CAUSED the win 20 moves later!",
            font_size=14, color=SAFE_COLOR, weight=BOLD
        ).next_to(curved_arrow, DOWN, buff=0.2)

        self.play(Create(curved_arrow), run_time=1)
        self.play(Write(connection_label), run_time=0.8)
        self.wait(2)

        # ─────────────────────────────────────────────────
        # PHASE 4: SL's LABELING PROBLEM
        # ─────────────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.6)

        phase4_title = Text(
            "Step 3: Supervised Learning's Impossible Task",
            font_size=26, color=DANGER_COLOR, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase4_title), run_time=0.8)

        # Show SL's requirement: label for EVERY state
        # Left: the requirement
        req_box = RoundedRectangle(
            width=5, height=5, corner_radius=0.2,
            fill_color="#fef2f2", fill_opacity=1,
            stroke_color=DANGER_COLOR, stroke_width=1.5
        ).shift(LEFT * 3.2 + DOWN * 0.3)

        req_title = Text(
            "SL Requirements", font_size=18,
            color=DANGER_COLOR, weight=BOLD
        ).move_to(req_box.get_top() + DOWN * 0.4)

        # Dataset table
        sl_rows = [
            ("Board State #1", "→", "Best Move?"),
            ("Board State #2", "→", "Best Move?"),
            ("Board State #3", "→", "Best Move?"),
            ("...", "", "..."),
            ("Board State #10³⁵", "→", "Best Move?"),
        ]

        table_entries = VGroup()
        for i, (state, arrow, move) in enumerate(sl_rows):
            row_text = Text(
                f"  {state}  {arrow}  {move}",
                font_size=12, color=TEXT_COLOR,
                font="JetBrains Mono"
            )
            table_entries.add(row_text)
        table_entries.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        table_entries.move_to(req_box.get_center() + DOWN * 0.1)

        self.play(FadeIn(req_box), Write(req_title), run_time=0.5)
        for entry in table_entries:
            self.play(FadeIn(entry, shift=RIGHT * 0.1), run_time=0.15)

        # Right: why this is impossible
        impossible_box = RoundedRectangle(
            width=5, height=5, corner_radius=0.2,
            fill_color="#fefce8", fill_opacity=1,
            stroke_color=WARN_COLOR, stroke_width=1.5
        ).shift(RIGHT * 3.2 + DOWN * 0.3)

        imp_title = Text(
            "Why This Is Impossible", font_size=18,
            color=WARN_COLOR, weight=BOLD
        ).move_to(impossible_box.get_top() + DOWN * 0.4)

        reasons = [
            ("1", "10³⁵ possible board states", "No expert can label them all"),
            ("2", "Moves have delayed effects", "Today's 'best' needs future info"),
            ("3", "No single correct answer", "Multiple paths can lead to victory"),
        ]

        reason_group = VGroup()
        for num, title_text, desc in reasons:
            num_circle = Circle(
                radius=0.18, fill_color=WARN_COLOR,
                fill_opacity=1, stroke_width=0
            )
            num_label = Text(num, font_size=14, color=WHITE, weight=BOLD)
            num_label.move_to(num_circle)
            r_title = Text(title_text, font_size=13, color=WARN_COLOR, weight=BOLD)
            r_desc = Text(desc, font_size=11, color=TEXT_COLOR)
            r_title.next_to(num_circle, RIGHT, buff=0.2)
            r_desc.next_to(r_title, DOWN, buff=0.08, aligned_edge=LEFT)
            row_group = VGroup(num_circle, num_label, r_title, r_desc)
            reason_group.add(row_group)

        reason_group.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        reason_group.move_to(impossible_box.get_center() + DOWN * 0.1)

        self.play(FadeIn(impossible_box), Write(imp_title), run_time=0.5)
        for reason in reason_group:
            self.play(FadeIn(reason), run_time=0.4)

        self.wait(2)

        # ─────────────────────────────────────────────────
        # PHASE 5: SL vs RL COMPARISON
        # ─────────────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.6)

        phase5_title = Text(
            "Step 4: How RL Solves This",
            font_size=30, color=RL_COLOR, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase5_title), run_time=0.8)

        # SL side
        sl_box = RoundedRectangle(
            width=5.5, height=4.2, corner_radius=0.2,
            fill_color="#eff6ff", fill_opacity=1,
            stroke_color=SL_COLOR, stroke_width=2
        ).shift(LEFT * 3.2 + DOWN * 0.2)

        sl_title = Text(
            "Supervised Learning", font_size=18,
            color=SL_COLOR, weight=BOLD
        ).move_to(sl_box.get_top() + DOWN * 0.35)

        sl_flow = VGroup()
        sl_steps = [
            ("Input:", "Board position"),
            ("Label:", "\"Correct\" move (from expert)"),
            ("Loss:", "predicted ≠ label → update"),
            ("Problem:", "NO concept of future outcome!"),
        ]
        for label, desc in sl_steps:
            l = Text(label, font_size=12, color=SL_COLOR, weight=BOLD)
            d = Text(desc, font_size=12, color=TEXT_COLOR)
            d.next_to(l, RIGHT, buff=0.15)
            sl_flow.add(VGroup(l, d))
        sl_flow.arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        sl_flow.move_to(sl_box.get_center() + DOWN * 0.1)

        # Highlight the problem row
        sl_problem_highlight = RoundedRectangle(
            width=5, height=0.4, corner_radius=0.08,
            stroke_color=DANGER_COLOR, stroke_width=2,
            fill_color=DANGER_COLOR, fill_opacity=0.08
        ).move_to(sl_flow[-1])

        self.play(FadeIn(sl_box), Write(sl_title), run_time=0.5)
        for step in sl_flow:
            self.play(FadeIn(step), run_time=0.3)
        self.play(Create(sl_problem_highlight), run_time=0.4)

        # RL side
        rl_box = RoundedRectangle(
            width=5.5, height=4.2, corner_radius=0.2,
            fill_color="#f5f3ff", fill_opacity=1,
            stroke_color=RL_COLOR, stroke_width=2
        ).shift(RIGHT * 3.2 + DOWN * 0.2)

        rl_title = Text(
            "Reinforcement Learning", font_size=18,
            color=RL_COLOR, weight=BOLD
        ).move_to(rl_box.get_top() + DOWN * 0.35)

        rl_flow = VGroup()
        rl_steps = [
            ("Input:", "Board position"),
            ("Action:", "Try a move (explore!)"),
            ("Reward:", "Win=+1, Lose=-1 (at game END)"),
            ("Magic:", "Backpropagate reward through time!"),
        ]
        for label, desc in rl_steps:
            l = Text(label, font_size=12, color=RL_COLOR, weight=BOLD)
            d = Text(desc, font_size=12, color=TEXT_COLOR)
            d.next_to(l, RIGHT, buff=0.15)
            rl_flow.add(VGroup(l, d))
        rl_flow.arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        rl_flow.move_to(rl_box.get_center() + DOWN * 0.1)

        # Highlight the magic row
        rl_magic_highlight = RoundedRectangle(
            width=5, height=0.4, corner_radius=0.08,
            stroke_color=SAFE_COLOR, stroke_width=2,
            fill_color=SAFE_COLOR, fill_opacity=0.08
        ).move_to(rl_flow[-1])

        self.play(FadeIn(rl_box), Write(rl_title), run_time=0.5)
        for step in rl_flow:
            self.play(FadeIn(step), run_time=0.3)
        self.play(Create(rl_magic_highlight), run_time=0.4)
        self.wait(2)

        # ─────────────────────────────────────────────────
        # PHASE 6: TEMPORAL DIFFERENCE — THE KEY MECHANISM
        # ─────────────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.6)

        phase6_title = Text(
            "Step 5: How RL Assigns Credit Backward Through Time",
            font_size=24, color=RL_COLOR, weight=BOLD
        ).to_edge(UP, buff=0.4)
        self.play(Write(phase6_title), run_time=0.8)

        # Game timeline with value propagation
        game_y = UP * 1.0
        game_line = Line(
            LEFT * 5.5 + game_y,
            RIGHT * 5.5 + game_y,
            stroke_color=GRAY_C, stroke_width=2
        )
        self.play(Create(game_line), run_time=0.5)

        # Game states
        states = [
            ("S₁", -5, GRAY_C),
            ("S₂", -3, GRAY_C),
            ("S₃", -1, GRAY_C),
            ("S₄", 1, GRAY_C),
            ("S₅", 3, GRAY_C),
            ("WIN", 5, SAFE_COLOR),
        ]

        state_dots = VGroup()
        state_labels = VGroup()
        value_labels = VGroup()

        for label, x_pos, color in states:
            dot = Dot(
                point=[x_pos, game_y[1], 0],
                color=color, radius=0.15
            )
            lbl = Text(
                label, font_size=14, color=color, weight=BOLD
            ).next_to(dot, UP, buff=0.2)
            val = Text(
                "V=?", font_size=12, color=GRAY_B
            ).next_to(dot, DOWN, buff=0.2)
            state_dots.add(dot)
            state_labels.add(lbl)
            value_labels.add(val)

        # Set WIN value
        value_labels[-1] = Text(
            "R=+1", font_size=13, color=SAFE_COLOR, weight=BOLD
        ).next_to(state_dots[-1], DOWN, buff=0.2)

        for i in range(6):
            self.play(
                FadeIn(state_dots[i], scale=1.3),
                FadeIn(state_labels[i]),
                FadeIn(value_labels[i]),
                run_time=0.25
            )

        # Draw arrows between states
        state_arrows = VGroup()
        for i in range(5):
            arr = Arrow(
                state_dots[i].get_right(),
                state_dots[i + 1].get_left(),
                color=GRAY_C, stroke_width=1.5, buff=0.18,
                max_tip_length_to_length_ratio=0.15
            )
            state_arrows.add(arr)
            self.play(GrowArrow(arr), run_time=0.15)

        self.wait(1)

        # Explanation text
        explain1 = Text(
            "At game end, RL gets the reward: Win = +1",
            font_size=16, color=TEXT_COLOR
        ).shift(DOWN * 0.5)
        self.play(Write(explain1), run_time=0.8)

        # Animate the WIN dot glowing
        self.play(
            state_dots[-1].animate.set_color(SAFE_COLOR).scale(1.3),
            run_time=0.5
        )
        self.wait(0.8)

        # Now show backward propagation
        explain2 = Text(
            "Then it propagates value BACKWARD through time:",
            font_size=16, color=RL_COLOR, weight=BOLD
        ).shift(DOWN * 1.2)
        self.play(Write(explain2), run_time=0.8)

        # Backward pass — update values from right to left
        gamma = 0.9
        values = [0] * 6
        values[5] = 1.0  # WIN reward

        for i in range(4, -1, -1):
            values[i] = gamma * values[i + 1]

        # Animate backward propagation
        for i in range(4, -1, -1):
            new_val = Text(
                f"V={values[i]:.2f}",
                font_size=13, color=RL_COLOR, weight=BOLD
            ).next_to(state_dots[i], DOWN, buff=0.2)

            # Create backward glow arrow
            if i < 5:
                back_arrow = Arrow(
                    state_dots[i + 1].get_left() + DOWN * 0.4,
                    state_dots[i].get_right() + DOWN * 0.4,
                    color=RL_COLOR, stroke_width=2, buff=0.15,
                    max_tip_length_to_length_ratio=0.2
                )
                self.play(
                    GrowArrow(back_arrow),
                    Transform(value_labels[i], new_val),
                    state_dots[i].animate.set_color(RL_COLOR),
                    run_time=0.5
                )
            else:
                self.play(
                    Transform(value_labels[i], new_val),
                    run_time=0.4
                )

        self.wait(1)

        # Key insight about the formula
        formula_box = RoundedRectangle(
            width=10, height=1.2, corner_radius=0.15,
            fill_color="#f5f3ff", fill_opacity=1,
            stroke_color=RL_COLOR, stroke_width=2
        ).shift(DOWN * 2.5)

        formula = MathTex(
            r"V(S_t) \leftarrow V(S_t) + \alpha \Big[ R_{t+1} + \gamma \, V(S_{t+1}) - V(S_t) \Big]",
            font_size=28, color=RL_COLOR
        ).move_to(formula_box.get_center() + UP * 0.05)

        formula_label = Text(
            "Temporal Difference Learning — the engine of credit assignment",
            font_size=12, color=TEXT_COLOR
        ).next_to(formula_box, DOWN, buff=0.15)

        self.play(FadeIn(formula_box), Write(formula), run_time=1)
        self.play(FadeIn(formula_label), run_time=0.5)
        self.wait(2.5)

        # ─────────────────────────────────────────────────
        # PHASE 7: THE CORE INSIGHT
        # ─────────────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.6)

        final_title = Text(
            "The Core Difference",
            font_size=36, color=ACCENT, weight=BOLD
        ).to_edge(UP, buff=0.5)
        self.play(Write(final_title), run_time=0.8)

        # SL box
        sl_final = RoundedRectangle(
            width=5, height=2.8, corner_radius=0.2,
            fill_color="#fef2f2", fill_opacity=1,
            stroke_color=DANGER_COLOR, stroke_width=2
        ).shift(LEFT * 3 + UP * 0.3)

        sl_final_title = Text(
            "Supervised Learning", font_size=18,
            color=DANGER_COLOR, weight=BOLD
        ).move_to(sl_final.get_top() + DOWN * 0.35)

        sl_final_text = Paragraph(
            "Needs: correct label NOW",
            "Scope: one input → one output",
            "Time: no temporal reasoning",
            "Result: can't handle sequences",
            font_size=13, color=TEXT_COLOR,
            line_spacing=0.75, alignment="left"
        ).move_to(sl_final.get_center() + DOWN * 0.15)

        # RL box
        rl_final = RoundedRectangle(
            width=5, height=2.8, corner_radius=0.2,
            fill_color="#ecfdf5", fill_opacity=1,
            stroke_color=SAFE_COLOR, stroke_width=2
        ).shift(RIGHT * 3 + UP * 0.3)

        rl_final_title = Text(
            "Reinforcement Learning", font_size=18,
            color=SAFE_COLOR, weight=BOLD
        ).move_to(rl_final.get_top() + DOWN * 0.35)

        rl_final_text = Paragraph(
            "Needs: reward signal (even delayed)",
            "Scope: sequences of decisions",
            "Time: propagates value backward",
            "Result: learns long-term strategy",
            font_size=13, color=TEXT_COLOR,
            line_spacing=0.75, alignment="left"
        ).move_to(rl_final.get_center() + DOWN * 0.15)

        # VS symbol
        vs_text = Text(
            "VS", font_size=28, color=ACCENT, weight=BOLD
        ).move_to((sl_final.get_right() + rl_final.get_left()) / 2 + UP * 0.3)

        self.play(
            FadeIn(sl_final), Write(sl_final_title), Write(sl_final_text),
            run_time=1
        )
        self.play(Write(vs_text), run_time=0.3)
        self.play(
            FadeIn(rl_final), Write(rl_final_title), Write(rl_final_text),
            run_time=1
        )

        # Bottom key insight
        insight_box = RoundedRectangle(
            width=11, height=1.4, corner_radius=0.2,
            fill_color="#fefce8", fill_opacity=1,
            stroke_color=WARN_COLOR, stroke_width=2
        ).shift(DOWN * 2.2)

        insight_text = Paragraph(
            "SL asks: 'What is the correct output for this input?'",
            "RL asks: 'What sequence of actions maximizes total future reward?'",
            font_size=15, color=TEXT_COLOR,
            line_spacing=0.8, alignment="center", weight=BOLD
        ).move_to(insight_box.get_center())

        self.play(FadeIn(insight_box), Write(insight_text), run_time=1.2)
        self.wait(3)

        # Final fade
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.5)
