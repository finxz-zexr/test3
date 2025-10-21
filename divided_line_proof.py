"""
Plato's Divided Line Paradox: A Geometric Proof that B = C
A Manim animation visualizing the proof from Republic Book VI

Author: Claude
Date: 2025-10-21
"""

from manim import *

# Color scheme inspired by ancient Greek aesthetics
EIKASIA_COLOR = "#8B7355"      # Earth brown
PISTIS_COLOR = "#D4A574"       # Sand/clay
DIANOIA_COLOR = "#5B7C99"      # Deep blue
NOESIS_COLOR = "#2C3E50"       # Deep indigo
ACCENT_COLOR = "#C9A961"       # Gold accent
TEXT_COLOR = "#2C3E50"         # Dark blue-gray

class TitleCard(Scene):
    def construct(self):
        # Title
        title = Text(
            "The Divided Line Paradox",
            font_size=60,
            color=TEXT_COLOR,
            weight=BOLD
        )

        subtitle = Text(
            "A Geometric Proof that B = C",
            font_size=40,
            color=ACCENT_COLOR
        )
        subtitle.next_to(title, DOWN, buff=0.3)

        # Greek decoration
        decoration = Text("✦ ✦ ✦", font_size=30, color=ACCENT_COLOR)
        decoration.next_to(subtitle, DOWN, buff=0.5)

        # Source citation
        source = Text(
            "Plato's Republic, Book VI",
            font_size=24,
            color=TEXT_COLOR,
            slant=ITALIC
        )
        source.next_to(decoration, DOWN, buff=0.5)

        # Citation
        citation = Text(
            "Using Euclid's Elements V.16, V.18",
            font_size=20,
            color=TEXT_COLOR
        )
        citation.next_to(source, DOWN, buff=0.3)

        # Animate
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle), run_time=1)
        self.play(FadeIn(decoration), run_time=0.5)
        self.play(FadeIn(source), run_time=1)
        self.play(FadeIn(citation), run_time=1)
        self.wait(2)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=1
        )


class DividedLineProof(Scene):
    def construct(self):
        # ========== PHASE 1: SETUP ==========
        self.setup_divided_line()

        # ========== PHASE 2: STATE THE GIVEN PROPORTION ==========
        self.state_given_proportion()

        # ========== PHASE 3: APPLY COMPONENDO ==========
        self.apply_componendo()

        # ========== PHASE 4: APPLY ALTERNATIO ==========
        self.apply_alternatio_first()

        # ========== PHASE 5: RETURN AND APPLY ALTERNATIO AGAIN ==========
        self.return_and_alternatio_again()

        # ========== PHASE 6: THE KEY INSIGHT ==========
        self.show_key_insight()

        # ========== PHASE 7: ALGEBRAIC MANIPULATION ==========
        self.algebraic_manipulation()

        # ========== PHASE 8: THE CONCLUSION ==========
        self.show_conclusion()

        # ========== PHASE 9: VISUAL SUMMARY ==========
        self.visual_summary()

    def setup_divided_line(self):
        """Phase 1: Setup the divided line with segments A, B, C, D"""

        # Title for this phase
        phase_title = Text(
            "Setup: The Divided Line",
            font_size=36,
            color=TEXT_COLOR
        ).to_edge(UP)

        self.play(Write(phase_title))
        self.wait(1)

        # Create the main line
        line_start = LEFT * 5.5
        line_end = RIGHT * 5.5
        main_line = Line(line_start, line_end, color=TEXT_COLOR, stroke_width=4)

        # Define segment lengths (A=2, B=3, C=3, D=4.5 to make A:B = C:D = 2:3)
        # Total = 12.5, we'll scale to fit
        total_length = 11  # Total visual length
        ratio_sum = 2 + 3 + 3 + 4.5  # 12.5

        a_len = (2 / ratio_sum) * total_length
        b_len = (3 / ratio_sum) * total_length
        c_len = (3 / ratio_sum) * total_length
        d_len = (4.5 / ratio_sum) * total_length

        # Calculate positions
        start_x = -5.5
        a_start = start_x
        a_end = a_start + a_len
        b_end = a_end + b_len
        c_end = b_end + c_len
        d_end = c_end + d_len

        # Store these for later use
        self.a_start = a_start
        self.a_end = a_end
        self.b_end = b_end
        self.c_end = c_end
        self.d_end = d_end
        self.line_y = -0.5

        # Create segment markers
        marker_a = Line(UP * 0.2 + LEFT * a_start, DOWN * 0.2 + LEFT * a_start,
                       color=TEXT_COLOR, stroke_width=4).shift(DOWN * self.line_y)
        marker_ab = Line(UP * 0.2 + LEFT * a_end, DOWN * 0.2 + LEFT * a_end,
                        color=TEXT_COLOR, stroke_width=4).shift(DOWN * self.line_y)
        marker_bc = Line(UP * 0.2 + LEFT * b_end, DOWN * 0.2 + LEFT * b_end,
                        color=TEXT_COLOR, stroke_width=4).shift(DOWN * self.line_y)
        marker_cd = Line(UP * 0.2 + LEFT * c_end, DOWN * 0.2 + LEFT * c_end,
                        color=TEXT_COLOR, stroke_width=4).shift(DOWN * self.line_y)
        marker_d = Line(UP * 0.2 + LEFT * d_end, DOWN * 0.2 + LEFT * d_end,
                       color=TEXT_COLOR, stroke_width=4).shift(DOWN * self.line_y)

        # Create colored segments
        seg_a = Line(LEFT * a_start, LEFT * a_end, color=EIKASIA_COLOR, stroke_width=8).shift(DOWN * self.line_y)
        seg_b = Line(LEFT * a_end, LEFT * b_end, color=PISTIS_COLOR, stroke_width=8).shift(DOWN * self.line_y)
        seg_c = Line(LEFT * b_end, LEFT * c_end, color=DIANOIA_COLOR, stroke_width=8).shift(DOWN * self.line_y)
        seg_d = Line(LEFT * c_end, LEFT * d_end, color=NOESIS_COLOR, stroke_width=8).shift(DOWN * self.line_y)

        # Store segments for later
        self.seg_a = seg_a
        self.seg_b = seg_b
        self.seg_c = seg_c
        self.seg_d = seg_d

        # Labels with Greek terms
        label_a_letter = MathTex("A", color=EIKASIA_COLOR, font_size=40)
        label_a_greek = Text("εἰκασία", font_size=20, color=EIKASIA_COLOR, slant=ITALIC)
        label_a_english = Text("(images)", font_size=16, color=EIKASIA_COLOR)
        label_a = VGroup(label_a_letter, label_a_greek, label_a_english).arrange(DOWN, buff=0.1)
        label_a.next_to(seg_a, DOWN, buff=0.5)

        label_b_letter = MathTex("B", color=PISTIS_COLOR, font_size=40)
        label_b_greek = Text("πίστις", font_size=20, color=PISTIS_COLOR, slant=ITALIC)
        label_b_english = Text("(belief)", font_size=16, color=PISTIS_COLOR)
        label_b = VGroup(label_b_letter, label_b_greek, label_b_english).arrange(DOWN, buff=0.1)
        label_b.next_to(seg_b, DOWN, buff=0.5)

        label_c_letter = MathTex("C", color=DIANOIA_COLOR, font_size=40)
        label_c_greek = Text("διάνοια", font_size=20, color=DIANOIA_COLOR, slant=ITALIC)
        label_c_english = Text("(reasoning)", font_size=16, color=DIANOIA_COLOR)
        label_c = VGroup(label_c_letter, label_c_greek, label_c_english).arrange(DOWN, buff=0.1)
        label_c.next_to(seg_c, DOWN, buff=0.5)

        label_d_letter = MathTex("D", color=NOESIS_COLOR, font_size=40)
        label_d_greek = Text("νόησις", font_size=20, color=NOESIS_COLOR, slant=ITALIC)
        label_d_english = Text("(intellection)", font_size=16, color=NOESIS_COLOR)
        label_d = VGroup(label_d_letter, label_d_greek, label_d_english).arrange(DOWN, buff=0.1)
        label_d.next_to(seg_d, DOWN, buff=0.5)

        # Store labels
        self.label_a = label_a
        self.label_b = label_b
        self.label_c = label_c
        self.label_d = label_d

        # Animate drawing the line
        self.play(Create(seg_a), Create(seg_b), Create(seg_c), Create(seg_d), run_time=2)
        self.play(
            Create(marker_a), Create(marker_ab), Create(marker_bc),
            Create(marker_cd), Create(marker_d),
            run_time=1
        )
        self.play(
            FadeIn(label_a), FadeIn(label_b), FadeIn(label_c), FadeIn(label_d),
            run_time=1.5
        )
        self.wait(1)

        # Show the realm divisions
        visible_bracket = BraceBetweenPoints(
            [a_start, self.line_y + 0.8, 0],
            [b_end, self.line_y + 0.8, 0],
            color=ACCENT_COLOR
        )
        visible_label = Text("Visible Realm (A+B)", font_size=24, color=ACCENT_COLOR)
        visible_label.next_to(visible_bracket, UP, buff=0.1)

        intelligible_bracket = BraceBetweenPoints(
            [b_end, self.line_y + 0.8, 0],
            [d_end, self.line_y + 0.8, 0],
            color=ACCENT_COLOR
        )
        intelligible_label = Text("Intelligible Realm (C+D)", font_size=24, color=ACCENT_COLOR)
        intelligible_label.next_to(intelligible_bracket, UP, buff=0.1)

        self.play(
            GrowFromCenter(visible_bracket),
            Write(visible_label),
            run_time=1.5
        )
        self.play(
            GrowFromCenter(intelligible_bracket),
            Write(intelligible_label),
            run_time=1.5
        )
        self.wait(1)

        # Show the key ratios
        ratio_text = MathTex(
            r"\frac{A+B}{C+D} = \frac{\text{Visible}}{\text{Intelligible}}",
            font_size=32,
            color=TEXT_COLOR
        ).to_edge(RIGHT).shift(UP * 2)

        subdivision_text = MathTex(
            r"\frac{A}{B} = \frac{C}{D}",
            font_size=32,
            color=TEXT_COLOR
        ).next_to(ratio_text, DOWN, buff=0.5)

        subdivision_label = Text(
            "Each realm subdivided\nin the same ratio",
            font_size=20,
            color=ACCENT_COLOR
        ).next_to(subdivision_text, DOWN, buff=0.3)

        self.play(Write(ratio_text), run_time=1.5)
        self.wait(0.5)
        self.play(Write(subdivision_text), run_time=1.5)
        self.play(FadeIn(subdivision_label), run_time=1)
        self.wait(2)

        # Store objects for later clearing
        self.phase_title = phase_title
        self.visible_bracket = visible_bracket
        self.visible_label = visible_label
        self.intelligible_bracket = intelligible_bracket
        self.intelligible_label = intelligible_label
        self.ratio_text = ratio_text
        self.subdivision_text = subdivision_text
        self.subdivision_label = subdivision_label
        self.markers = VGroup(marker_a, marker_ab, marker_bc, marker_cd, marker_d)

    def state_given_proportion(self):
        """Phase 2: State the given proportion clearly"""

        # Clear previous phase elements
        self.play(
            FadeOut(self.phase_title),
            FadeOut(self.visible_bracket),
            FadeOut(self.visible_label),
            FadeOut(self.intelligible_bracket),
            FadeOut(self.intelligible_label),
            FadeOut(self.ratio_text),
            FadeOut(self.subdivision_label),
            run_time=1
        )

        # New phase title
        phase_title = Text(
            "The Given Proportion",
            font_size=36,
            color=TEXT_COLOR
        ).to_edge(UP)

        self.play(Write(phase_title))
        self.wait(0.5)

        # Move subdivision text to center and highlight it
        self.play(
            self.subdivision_text.animate.scale(1.5).move_to(UP * 2),
            run_time=1.5
        )

        # Add classical notation
        classical = MathTex(
            r"A : B :: C : D",
            font_size=48,
            color=TEXT_COLOR
        ).next_to(self.subdivision_text, DOWN, buff=0.8)

        classical_label = Text(
            "Classical notation",
            font_size=20,
            color=ACCENT_COLOR,
            slant=ITALIC
        ).next_to(classical, DOWN, buff=0.3)

        self.play(Write(classical), run_time=1.5)
        self.play(FadeIn(classical_label), run_time=0.8)
        self.wait(1)

        # Highlight as fundamental assumption
        assumption_box = SurroundingRectangle(
            self.subdivision_text,
            color=ACCENT_COLOR,
            buff=0.2,
            stroke_width=3
        )

        assumption_text = Text(
            "Fundamental Assumption",
            font_size=24,
            color=ACCENT_COLOR,
            weight=BOLD
        ).next_to(assumption_box, UP, buff=0.3)

        self.play(Create(assumption_box), run_time=1)
        self.play(Write(assumption_text), run_time=1)
        self.wait(2)

        # Store for next phase
        self.phase2_title = phase_title
        self.classical = classical
        self.classical_label = classical_label
        self.assumption_box = assumption_box
        self.assumption_text = assumption_text

    def apply_componendo(self):
        """Phase 3: Apply Componendo (Euclid V.18)"""

        # Clear previous elements
        self.play(
            FadeOut(self.phase2_title),
            FadeOut(self.classical),
            FadeOut(self.classical_label),
            FadeOut(self.assumption_box),
            FadeOut(self.assumption_text),
            run_time=1
        )

        # New phase title
        phase_title = Text(
            "Componendo (Euclid V.18)",
            font_size=36,
            color=TEXT_COLOR
        ).to_edge(UP)

        self.play(
            Write(phase_title),
            self.subdivision_text.animate.scale(0.8).move_to(UP * 2.5),
            run_time=1
        )

        # Explanation
        explanation = Text(
            'If A/B = C/D, then (A+B)/B = (C+D)/D',
            font_size=24,
            color=ACCENT_COLOR
        ).next_to(self.subdivision_text, DOWN, buff=0.5)

        explanation2 = Text(
            '"Adding numerator to denominator on both sides"',
            font_size=20,
            color=TEXT_COLOR,
            slant=ITALIC
        ).next_to(explanation, DOWN, buff=0.3)

        self.play(Write(explanation), run_time=1.5)
        self.play(FadeIn(explanation2), run_time=1)
        self.wait(1.5)

        # Show the transformation
        arrow = MathTex(r"\Downarrow", font_size=48, color=ACCENT_COLOR)
        arrow.next_to(explanation2, DOWN, buff=0.3)

        componendo_result = MathTex(
            r"\frac{A+B}{B} = \frac{C+D}{D}",
            font_size=44,
            color=TEXT_COLOR
        ).next_to(arrow, DOWN, buff=0.3)

        self.play(GrowFromCenter(arrow), run_time=0.8)
        self.play(Write(componendo_result), run_time=1.5)
        self.wait(1)

        # Show on the line with brackets
        ab_bracket = BraceBetweenPoints(
            [self.a_start, self.line_y - 1.2, 0],
            [self.b_end, self.line_y - 1.2, 0],
            direction=DOWN,
            color=PISTIS_COLOR
        )
        ab_label = MathTex("A+B", font_size=28, color=PISTIS_COLOR)
        ab_label.next_to(ab_bracket, DOWN, buff=0.1)

        cd_bracket = BraceBetweenPoints(
            [self.b_end, self.line_y - 1.2, 0],
            [self.d_end, self.line_y - 1.2, 0],
            direction=DOWN,
            color=DIANOIA_COLOR
        )
        cd_label = MathTex("C+D", font_size=28, color=DIANOIA_COLOR)
        cd_label.next_to(cd_bracket, DOWN, buff=0.1)

        self.play(
            GrowFromCenter(ab_bracket),
            Write(ab_label),
            run_time=1.2
        )
        self.play(
            GrowFromCenter(cd_bracket),
            Write(cd_label),
            run_time=1.2
        )
        self.wait(2)

        # Store for next phase
        self.phase3_title = phase_title
        self.explanation = explanation
        self.explanation2 = explanation2
        self.arrow = arrow
        self.componendo_result = componendo_result
        self.ab_bracket = ab_bracket
        self.ab_label = ab_label
        self.cd_bracket = cd_bracket
        self.cd_label = cd_label

    def apply_alternatio_first(self):
        """Phase 4: Apply Alternatio (Euclid V.16) to componendo result"""

        # Clear previous elements
        self.play(
            FadeOut(self.phase3_title),
            FadeOut(self.explanation),
            FadeOut(self.explanation2),
            FadeOut(self.arrow),
            FadeOut(self.subdivision_text),
            FadeOut(self.ab_bracket),
            FadeOut(self.ab_label),
            FadeOut(self.cd_bracket),
            FadeOut(self.cd_label),
            run_time=1
        )

        # New phase title
        phase_title = Text(
            "Alternatio (Euclid V.16)",
            font_size=36,
            color=TEXT_COLOR
        ).to_edge(UP)

        self.play(
            Write(phase_title),
            self.componendo_result.animate.move_to(UP * 2.5),
            run_time=1
        )

        # Explanation
        explanation = Text(
            'Rearranging the proportion: "swapping the means"',
            font_size=24,
            color=ACCENT_COLOR
        ).next_to(self.componendo_result, DOWN, buff=0.5)

        explanation2 = MathTex(
            r"\text{If } \frac{a}{b} = \frac{c}{d} \text{ then } \frac{a}{c} = \frac{b}{d}",
            font_size=24,
            color=TEXT_COLOR
        ).next_to(explanation, DOWN, buff=0.3)

        self.play(Write(explanation), run_time=1.5)
        self.play(Write(explanation2), run_time=1.5)
        self.wait(1.5)

        # Show the transformation
        arrow = MathTex(r"\Downarrow", font_size=48, color=ACCENT_COLOR)
        arrow.next_to(explanation2, DOWN, buff=0.3)

        alternatio_result = MathTex(
            r"\frac{A+B}{C+D} = \frac{B}{D}",
            font_size=44,
            color=TEXT_COLOR
        ).next_to(arrow, DOWN, buff=0.3)

        # Highlight this as important
        result_box = SurroundingRectangle(
            alternatio_result,
            color=ACCENT_COLOR,
            buff=0.2,
            stroke_width=3
        )

        self.play(GrowFromCenter(arrow), run_time=0.8)
        self.play(Write(alternatio_result), run_time=1.5)
        self.play(Create(result_box), run_time=1)
        self.wait(2)

        # Store for next phase
        self.phase4_title = phase_title
        self.phase4_explanation = explanation
        self.phase4_explanation2 = explanation2
        self.phase4_arrow = arrow
        self.alternatio_result = alternatio_result
        self.result_box = result_box

    def return_and_alternatio_again(self):
        """Phase 5: Return to original and apply alternatio again"""

        # Clear previous elements
        self.play(
            FadeOut(self.phase4_title),
            FadeOut(self.phase4_explanation),
            FadeOut(self.phase4_explanation2),
            FadeOut(self.phase4_arrow),
            FadeOut(self.componendo_result),
            run_time=1
        )

        # Move first result to the side
        self.play(
            self.alternatio_result.animate.scale(0.8).to_edge(RIGHT).shift(UP * 1.5),
            self.result_box.animate.scale(0.8).to_edge(RIGHT).shift(UP * 1.5),
            run_time=1.5
        )

        result1_label = Text("Result 1", font_size=20, color=ACCENT_COLOR)
        result1_label.next_to(self.result_box, UP, buff=0.2)
        self.play(FadeIn(result1_label), run_time=0.5)

        # New phase title
        phase_title = Text(
            "Apply Alternatio to Original Proportion",
            font_size=32,
            color=TEXT_COLOR
        ).to_edge(UP)

        self.play(Write(phase_title))
        self.wait(0.5)

        # Show original again
        original = MathTex(
            r"\frac{A}{B} = \frac{C}{D}",
            font_size=40,
            color=TEXT_COLOR
        ).move_to(UP * 2)

        original_label = Text(
            "Original proportion",
            font_size=20,
            color=ACCENT_COLOR,
            slant=ITALIC
        ).next_to(original, UP, buff=0.2)

        self.play(Write(original), FadeIn(original_label), run_time=1.5)
        self.wait(1)

        # Apply alternatio
        alternatio_text = Text(
            "Applying alternatio:",
            font_size=24,
            color=ACCENT_COLOR
        ).next_to(original, DOWN, buff=0.5)

        arrow = MathTex(r"\Downarrow", font_size=40, color=ACCENT_COLOR)
        arrow.next_to(alternatio_text, DOWN, buff=0.2)

        alternatio_result2 = MathTex(
            r"\frac{A}{C} = \frac{B}{D}",
            font_size=44,
            color=TEXT_COLOR
        ).next_to(arrow, DOWN, buff=0.3)

        result2_box = SurroundingRectangle(
            alternatio_result2,
            color=ACCENT_COLOR,
            buff=0.2,
            stroke_width=3
        )

        self.play(Write(alternatio_text), run_time=1)
        self.play(GrowFromCenter(arrow), run_time=0.8)
        self.play(Write(alternatio_result2), run_time=1.5)
        self.play(Create(result2_box), run_time=1)
        self.wait(1)

        # Move to side as Result 2
        self.play(
            alternatio_result2.animate.scale(0.8).to_edge(RIGHT).shift(DOWN * 0.5),
            result2_box.animate.scale(0.8).to_edge(RIGHT).shift(DOWN * 0.5),
            run_time=1.5
        )

        result2_label = Text("Result 2", font_size=20, color=ACCENT_COLOR)
        result2_label.next_to(result2_box, UP, buff=0.2)
        self.play(FadeIn(result2_label), run_time=0.5)

        self.wait(2)

        # Store for next phase
        self.phase5_title = phase_title
        self.original = original
        self.original_label = original_label
        self.alternatio_text = alternatio_text
        self.phase5_arrow = arrow
        self.alternatio_result2 = alternatio_result2
        self.result2_box = result2_box
        self.result1_label = result1_label
        self.result2_label = result2_label

    def show_key_insight(self):
        """Phase 6: The key insight - both equal B/D"""

        # Clear center area
        self.play(
            FadeOut(self.phase5_title),
            FadeOut(self.original),
            FadeOut(self.original_label),
            FadeOut(self.alternatio_text),
            FadeOut(self.phase5_arrow),
            run_time=1
        )

        # New phase title
        phase_title = Text(
            "The Key Insight",
            font_size=36,
            color=ACCENT_COLOR,
            weight=BOLD
        ).to_edge(UP)

        self.play(Write(phase_title))
        self.wait(0.5)

        # Show both results equal B/D
        insight_text = Text(
            "Both results equal B/D:",
            font_size=28,
            color=TEXT_COLOR
        ).move_to(UP * 1.5)

        self.play(Write(insight_text), run_time=1)

        # Copy results to center
        result1_copy = MathTex(
            r"\frac{A+B}{C+D} = \frac{B}{D}",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(insight_text, DOWN, buff=0.5)

        result2_copy = MathTex(
            r"\frac{A}{C} = \frac{B}{D}",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(result1_copy, DOWN, buff=0.4)

        self.play(
            TransformFromCopy(self.alternatio_result, result1_copy),
            run_time=1.5
        )
        self.play(
            TransformFromCopy(self.alternatio_result2, result2_copy),
            run_time=1.5
        )
        self.wait(1)

        # Highlight B/D in both
        bd1 = result1_copy[0][6:9]  # B/D part
        bd2 = result2_copy[0][4:7]   # B/D part

        bd_boxes = VGroup(
            SurroundingRectangle(bd1, color=ACCENT_COLOR, buff=0.05),
            SurroundingRectangle(bd2, color=ACCENT_COLOR, buff=0.05)
        )

        self.play(Create(bd_boxes), run_time=1)
        self.wait(1)

        # Therefore...
        therefore = Text(
            "Therefore:",
            font_size=28,
            color=ACCENT_COLOR,
            weight=BOLD
        ).next_to(result2_copy, DOWN, buff=0.6)

        conclusion = MathTex(
            r"\frac{A+B}{C+D} = \frac{A}{C}",
            font_size=44,
            color=TEXT_COLOR
        ).next_to(therefore, DOWN, buff=0.3)

        conclusion_box = SurroundingRectangle(
            conclusion,
            color=ACCENT_COLOR,
            buff=0.2,
            stroke_width=4
        )

        self.play(Write(therefore), run_time=1)
        self.play(Write(conclusion), run_time=1.5)
        self.play(Create(conclusion_box), run_time=1)
        self.wait(2)

        # Store for next phase
        self.phase6_title = phase_title
        self.insight_text = insight_text
        self.result1_copy = result1_copy
        self.result2_copy = result2_copy
        self.bd_boxes = bd_boxes
        self.therefore = therefore
        self.conclusion = conclusion
        self.conclusion_box = conclusion_box

    def algebraic_manipulation(self):
        """Phase 7: Algebraic manipulation to get CB = AD"""

        # Clear everything except the conclusion
        self.play(
            FadeOut(self.phase6_title),
            FadeOut(self.insight_text),
            FadeOut(self.result1_copy),
            FadeOut(self.result2_copy),
            FadeOut(self.bd_boxes),
            FadeOut(self.therefore),
            FadeOut(self.result_box),
            FadeOut(self.result2_box),
            FadeOut(self.result1_label),
            FadeOut(self.result2_label),
            FadeOut(self.alternatio_result),
            FadeOut(self.alternatio_result2),
            run_time=1
        )

        # New phase title
        phase_title = Text(
            "Algebraic Manipulation",
            font_size=36,
            color=TEXT_COLOR
        ).to_edge(UP)

        self.play(
            Write(phase_title),
            self.conclusion.animate.move_to(UP * 2.5),
            self.conclusion_box.animate.move_to(UP * 2.5),
            run_time=1
        )
        self.wait(0.5)

        # Step 1: Cross multiply
        step1_label = Text(
            "Cross multiply:",
            font_size=24,
            color=ACCENT_COLOR
        ).next_to(self.conclusion, DOWN, buff=0.6)

        step1 = MathTex(
            r"C(A+B) = A(C+D)",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(step1_label, DOWN, buff=0.3)

        self.play(Write(step1_label), run_time=1)
        self.play(Write(step1), run_time=1.5)
        self.wait(1)

        # Step 2: Expand
        arrow1 = MathTex(r"\Downarrow", font_size=36, color=ACCENT_COLOR)
        arrow1.next_to(step1, DOWN, buff=0.2)

        step2_label = Text(
            "Expand:",
            font_size=24,
            color=ACCENT_COLOR
        ).next_to(arrow1, DOWN, buff=0.2)

        step2 = MathTex(
            r"CA + CB = AC + AD",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(step2_label, DOWN, buff=0.3)

        self.play(GrowFromCenter(arrow1), run_time=0.6)
        self.play(Write(step2_label), run_time=1)
        self.play(Write(step2), run_time=1.5)
        self.wait(1)

        # Step 3: Simplify (cancel CA from both sides)
        arrow2 = MathTex(r"\Downarrow", font_size=36, color=ACCENT_COLOR)
        arrow2.next_to(step2, DOWN, buff=0.2)

        step3_label = Text(
            "Simplify (cancel CA):",
            font_size=24,
            color=ACCENT_COLOR
        ).next_to(arrow2, DOWN, buff=0.2)

        step3 = MathTex(
            r"CB = AD",
            font_size=44,
            color=TEXT_COLOR
        ).next_to(step3_label, DOWN, buff=0.3)

        step3_box = SurroundingRectangle(
            step3,
            color=ACCENT_COLOR,
            buff=0.2,
            stroke_width=4
        )

        self.play(GrowFromCenter(arrow2), run_time=0.6)
        self.play(Write(step3_label), run_time=1)
        self.play(Write(step3), run_time=1.5)
        self.play(Create(step3_box), run_time=1)
        self.wait(2)

        # Store for next phase
        self.phase7_title = phase_title
        self.step1_label = step1_label
        self.step1 = step1
        self.arrow1 = arrow1
        self.step2_label = step2_label
        self.step2 = step2
        self.arrow2 = arrow2
        self.step3_label = step3_label
        self.step3 = step3
        self.step3_box = step3_box

    def show_conclusion(self):
        """Phase 8: The final conclusion - C = B"""

        # Clear previous
        self.play(
            FadeOut(self.phase7_title),
            FadeOut(self.conclusion),
            FadeOut(self.conclusion_box),
            FadeOut(self.step1_label),
            FadeOut(self.step1),
            FadeOut(self.arrow1),
            FadeOut(self.step2_label),
            FadeOut(self.step2),
            FadeOut(self.arrow2),
            FadeOut(self.step3_label),
            run_time=1
        )

        # New phase title
        phase_title = Text(
            "The Conclusion",
            font_size=36,
            color=ACCENT_COLOR,
            weight=BOLD
        ).to_edge(UP)

        self.play(
            Write(phase_title),
            self.step3.animate.move_to(UP * 2),
            self.step3_box.animate.move_to(UP * 2),
            run_time=1
        )
        self.wait(0.5)

        # Show original proportion gives BC = AD too
        remember = Text(
            "But remember, from the original proportion A/B = C/D:",
            font_size=24,
            color=TEXT_COLOR
        ).next_to(self.step3, DOWN, buff=0.6)

        self.play(Write(remember), run_time=1.5)
        self.wait(1)

        original_cross = MathTex(
            r"AD = BC",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(remember, DOWN, buff=0.4)

        self.play(Write(original_cross), run_time=1.5)
        self.wait(1)

        # So we have both
        we_proved = Text(
            "We just proved:",
            font_size=24,
            color=ACCENT_COLOR
        ).next_to(original_cross, DOWN, buff=0.5).shift(LEFT * 2)

        cb_equals_ad = MathTex(
            r"CB = AD",
            font_size=32,
            color=TEXT_COLOR
        ).next_to(we_proved, RIGHT, buff=0.3)

        self.play(Write(we_proved), Write(cb_equals_ad), run_time=1.5)
        self.wait(1)

        # Therefore
        therefore = Text(
            "Therefore:",
            font_size=28,
            color=ACCENT_COLOR,
            weight=BOLD
        ).next_to(we_proved, DOWN, buff=0.6).shift(RIGHT * 1.5)

        both_equal = MathTex(
            r"CB = BC",
            font_size=36,
            color=TEXT_COLOR
        ).next_to(therefore, DOWN, buff=0.3)

        self.play(Write(therefore), run_time=1)
        self.play(Write(both_equal), run_time=1.5)
        self.wait(1)

        # Final conclusion
        final_arrow = MathTex(r"\Downarrow", font_size=48, color=ACCENT_COLOR)
        final_arrow.next_to(both_equal, DOWN, buff=0.3)

        final_conclusion = MathTex(
            r"C = B",
            font_size=60,
            color=ACCENT_COLOR,
            weight=BOLD
        ).next_to(final_arrow, DOWN, buff=0.3)

        final_box = SurroundingRectangle(
            final_conclusion,
            color=ACCENT_COLOR,
            buff=0.3,
            stroke_width=6
        )

        self.play(GrowFromCenter(final_arrow), run_time=1)
        self.play(Write(final_conclusion), run_time=2)
        self.play(Create(final_box), run_time=1.5)
        self.wait(2)

        # Store for next phase
        self.phase8_title = phase_title
        self.remember = remember
        self.original_cross = original_cross
        self.we_proved = we_proved
        self.cb_equals_ad = cb_equals_ad
        self.therefore = therefore
        self.both_equal = both_equal
        self.final_arrow = final_arrow
        self.final_conclusion = final_conclusion
        self.final_box = final_box

    def visual_summary(self):
        """Phase 9: Visual summary showing B = C on the line"""

        # Clear all algebra
        self.play(
            *[FadeOut(mob) for mob in [
                self.phase8_title, self.step3, self.step3_box,
                self.remember, self.original_cross, self.we_proved,
                self.cb_equals_ad, self.therefore, self.both_equal,
                self.final_arrow, self.final_conclusion, self.final_box
            ]],
            run_time=1.5
        )

        # New phase title
        phase_title = Text(
            "Visual Summary",
            font_size=36,
            color=TEXT_COLOR
        ).to_edge(UP)

        self.play(Write(phase_title))
        self.wait(0.5)

        # Highlight B and C segments as equal
        self.play(
            self.seg_b.animate.set_stroke(width=12),
            self.seg_c.animate.set_stroke(width=12),
            run_time=1
        )

        # Add equal sign between them
        equal_sign = MathTex(
            "=",
            font_size=72,
            color=ACCENT_COLOR
        ).move_to([
            (self.b_end + self.b_end) / 2,
            self.line_y + 1.5,
            0
        ])

        self.play(Write(equal_sign), run_time=1.5)
        self.wait(1)

        # Show they are the same length
        b_length_brace = Brace(self.seg_b, direction=UP, color=PISTIS_COLOR)
        c_length_brace = Brace(self.seg_c, direction=DOWN, color=DIANOIA_COLOR)

        self.play(
            GrowFromCenter(b_length_brace),
            GrowFromCenter(c_length_brace),
            run_time=1.5
        )
        self.wait(1)

        # Result statement
        result = MathTex(
            r"B = C",
            font_size=52,
            color=ACCENT_COLOR,
            weight=BOLD
        ).to_edge(RIGHT).shift(UP * 1)

        result_box = SurroundingRectangle(
            result,
            color=ACCENT_COLOR,
            buff=0.3,
            stroke_width=4
        )

        self.play(Write(result), Create(result_box), run_time=1.5)
        self.wait(1)

        # Philosophical significance
        significance_title = Text(
            "Philosophical Significance:",
            font_size=26,
            color=ACCENT_COLOR,
            weight=BOLD
        ).next_to(result_box, DOWN, buff=0.8)

        significance1 = Text(
            "Mathematical reasoning (διάνοια)",
            font_size=20,
            color=DIANOIA_COLOR
        ).next_to(significance_title, DOWN, buff=0.3)

        significance2 = Text(
            "and",
            font_size=18,
            color=TEXT_COLOR
        ).next_to(significance1, DOWN, buff=0.15)

        significance3 = Text(
            "Physical belief (πίστις)",
            font_size=20,
            color=PISTIS_COLOR
        ).next_to(significance2, DOWN, buff=0.15)

        significance4 = Text(
            "occupy equal epistemological space",
            font_size=18,
            color=TEXT_COLOR,
            slant=ITALIC
        ).next_to(significance3, DOWN, buff=0.3)

        self.play(Write(significance_title), run_time=1)
        self.play(
            FadeIn(significance1),
            FadeIn(significance2),
            FadeIn(significance3),
            run_time=2
        )
        self.play(Write(significance4), run_time=1.5)
        self.wait(2)

        # The paradox
        paradox = Text(
            "The Divided Line Paradox Resolved",
            font_size=24,
            color=ACCENT_COLOR,
            weight=BOLD
        ).next_to(significance4, DOWN, buff=0.6)

        self.play(Write(paradox), run_time=1.5)
        self.wait(3)

        # Fade all
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=2)
        self.wait(1)


class EndCard(Scene):
    def construct(self):
        # Thank you message
        thanks = Text(
            "Q.E.D.",
            font_size=72,
            color=ACCENT_COLOR,
            weight=BOLD
        )

        # Latin: Quod Erat Demonstrandum
        qed_full = Text(
            "Quod Erat Demonstrandum",
            font_size=28,
            color=TEXT_COLOR,
            slant=ITALIC
        ).next_to(thanks, DOWN, buff=0.4)

        # Citation
        citation1 = Text(
            "Plato's Republic, Book VI (509d-511e)",
            font_size=22,
            color=TEXT_COLOR
        ).next_to(qed_full, DOWN, buff=0.8)

        citation2 = Text(
            "Euclid's Elements, Book V",
            font_size=22,
            color=TEXT_COLOR
        ).next_to(citation1, DOWN, buff=0.2)

        # Decoration
        decoration = Text("✦ ✦ ✦", font_size=30, color=ACCENT_COLOR)
        decoration.next_to(citation2, DOWN, buff=0.5)

        # Animate
        self.play(Write(thanks), run_time=1.5)
        self.play(FadeIn(qed_full), run_time=1)
        self.wait(1)
        self.play(FadeIn(citation1), FadeIn(citation2), run_time=1.5)
        self.play(FadeIn(decoration), run_time=0.8)
        self.wait(3)
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
