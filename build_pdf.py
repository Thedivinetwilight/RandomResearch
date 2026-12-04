from fpdf import FPDF

class PlaybookPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(100, 116, 139)
            self.cell(0, 8, "12-Week Adolescent Fitness & Recomposition Playbook", align="L")
            self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(100, 116, 139)
        self.cell(0, 10, f"Page {self.page_no()}", align="R")

    def section_title(self, title):
        self.ln(3)
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(15, 23, 42)
        self.cell(0, 8, title, ln=True)
        self.set_draw_color(14, 165, 233)
        self.set_line_width(0.6)
        self.line(self.get_x(), self.get_y(), self.get_x() + 180, self.get_y())
        self.ln(4)

    def sub_title(self, title):
        self.set_font("Helvetica", "B", 10.5)
        self.set_text_color(3, 105, 161)
        self.cell(0, 7, title, ln=True)

    def body_text(self, text):
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(30, 41, 59)
        self.multi_cell(0, 5.2, text)
        self.ln(2)

    def bullet(self, lead, text):
        self.set_font("Helvetica", "B", 9.5)
        self.set_text_color(30, 41, 59)
        self.write(5.2, f"- {lead}: ")
        self.set_font("Helvetica", "", 9.5)
        self.multi_cell(0, 5.2, text)
        self.ln(1)

    def workout_table(self, rows):
        col_w = [62, 26, 18, 74]
        self.set_font("Helvetica", "B", 8.8)
        self.set_fill_color(241, 245, 249)
        self.set_text_color(15, 23, 42)
        headers = ["Exercise", "Sets x Reps", "Rest", "Key Cue / Purpose"]
        for i, h in enumerate(headers):
            self.cell(col_w[i], 7, h, border=1, fill=True)
        self.ln()
        self.set_font("Helvetica", "", 8.6)
        self.set_text_color(30, 41, 59)
        for r in rows:
            for i, val in enumerate(r):
                self.cell(col_w[i], 6.5, val, border=1)
            self.ln()
        self.ln(3)

pdf = PlaybookPDF()
pdf.set_auto_page_break(auto=True, margin=16)
pdf.add_page()

# Hero Banner
pdf.set_fill_color(15, 23, 42)
pdf.set_text_color(255, 255, 255)
pdf.set_font("Helvetica", "B", 17)
pdf.cell(0, 12, "  12-Week Adolescent Fitness & Recomposition Playbook", ln=True, fill=True)
pdf.set_font("Helvetica", "", 9.5)
pdf.set_text_color(203, 213, 225)
pdf.cell(0, 8, "  3-Day Full-Body Training | Progressive Abs | Posture Fix (APT & Rounded Shoulders) | Tamil Nadu Nutrition", ln=True, fill=True)
pdf.ln(5)

pdf.body_text(
    "Core Principle: At age 15, you are still growing in height, bone density, and muscle. Do NOT chase 10% body fat with crash diets. "
    "Combine 3x/week full-body lifting, 2x/week cardio + daily walking, 8-10 hours of sleep, and the Plate Method to build an athletic hybrid physique safely over 6-18 months."
)

pdf.section_title("1. 3-Day Full-Body + 2-Day Cardio Schedule")
pdf.body_text("5-Minute Universal Warm-Up: 2 min brisk walk/bike -> 10 bodyweight squats -> 10 arm circles/band pull-aparts -> 1-2 light warm-up sets on your first lift. Session time: 50-65 min (45-50 min if supersetting the last two exercises).")

pdf.sub_title("Monday (Day 1) - Squat, Horizontal Push, Vertical Pull + Posture/Abs")
pdf.workout_table([
    ["Goblet or Barbell Back Squat", "3 x 8-12", "2 min", "Brace core, control down 2s; quads & glutes"],
    ["Chest Press Machine / DB Bench", "3 x 8-12", "2 min", "Pinch shoulder blades back against bench"],
    ["Lat Pulldown", "3 x 8-12", "90s", "Pull elbows down toward ribs; V-taper lats"],
    ["Seated Leg Curl", "3 x 10-12", "90s", "Control return 2s; hamstrings"],
    ["Face Pull / Rear-Delt Fly", "2 x 12-15", "60s", "Pull to forehead/ears; fixes rounded shoulders"],
    ["Standing Calf Raise", "2 x 12-15", "60s", "Full stretch at bottom (1s pause)"],
    ["Deadbug or Plank (Abs)", "2 x 30-45s", "60s", "Tuck ribs down, squeeze glutes; fixes APT"],
])

pdf.sub_title("Wednesday (Day 2) - Hip Hinge, Incline Push, Row + Delts/Arms/Abs")
pdf.workout_table([
    ["Romanian Deadlift (DB/BB)", "3 x 8-12", "2 min", "Push hips back, flat back, squeeze glutes"],
    ["Incline Dumbbell Press", "3 x 8-12", "90s", "30-45 deg bench; upper chest"],
    ["Seated Cable Row", "3 x 10-12", "90s", "Pull shoulder blades back & down, pause 1s"],
    ["DB Split Squat or Leg Press", "2 x 10-12", "90s", "Knee tracks over toes; unilateral legs"],
    ["DB Lateral Raise", "2 x 12-15", "60s", "Raise to shoulder height; shoulder width"],
    ["DB Bicep Curl", "2 x 10-12", "60s", "Elbows pinned at sides, no swinging"],
    ["Cable Crunch / Hanging Raises", "2-3 x 10-15", "60s", "Curl ribs/pelvis; builds 3D abs"],
])

pdf.sub_title("Friday (Day 3) - Leg Press, Overhead Push, Pull + Arms/Calves/Abs")
pdf.workout_table([
    ["Leg Press or Goblet Squat", "3 x 10-12", "2 min", "Controlled depth, push through mid-foot"],
    ["DB Overhead Press", "3 x 8-12", "90s", "Squeeze glutes/abs; don't arch lower back"],
    ["Chest-Supported Row / Pull-Up", "3 x 8-12", "90s", "Full stretch and squeeze; upper back"],
    ["DB Hammer Curl", "2 x 10-12", "60s", "Targets brachialis & forearms"],
    ["Triceps Rope Pushdown / Ext", "2 x 10-12", "60s", "Elbows pinned, full extension"],
    ["Standing / Seated Calf Raise", "2 x 12-15", "60s", "Controlled tempo"],
    ["Pallof Press or Side Plank (Abs)", "2 x 10-12/30s", "60s", "Anti-rotation & obliques; tightens waist"],
])

pdf.body_text("Tuesday & Thursday (Cardio): 25-30 min brisk walking, cycling, swimming, or sport at a conversational pace.\nProgression Rule: Stop every set with 1-3 reps in reserve (RIR). When you hit the top of the rep range on all sets with clean form, add 2.5 kg (upper) or 2.5-5 kg (lower) next session. For small isolations (lateral raises/curls), expand reps to 12-15 before jumping weight.")

pdf.add_page()
pdf.section_title("2. Posture Fix: APT & Rounded Shoulders (5-Min Daily Reset)")
pdf.body_text("You cannot out-stretch 8 hours of sitting. Break up studying/gaming every 45-60 minutes with a 5-minute walk, and do this 5-minute reset daily:")
pdf.bullet("Half-Kneeling Hip Flexor Stretch (APT)", "2 x 30 sec/side. Squeeze your back glute to feel the stretch in the front of the hip, not your lower back.")
pdf.bullet("Doorway Pec Stretch (Rounded Shoulders)", "2 x 30 sec. Gentle chest stretch, no shoulder pinching.")
pdf.bullet("Wall Angels or Band Pull-Aparts", "2 x 12 reps during study/gaming breaks.")

pdf.section_title("3. Tamil Nadu Plate Method & Fat-Loss Habits")
pdf.body_text("No Calorie Counting, No Fasting: Focus on food quality, protein at every meal, and cutting liquid calories.")
pdf.bullet("Lunch & Dinner Plate Method", "1/2 plate vegetables (poriyal, kootu, keerai), 1/4 plate protein (chicken, fish, eggs, paneer, soya chunks, thick dal/rajma/chana), 1/4 plate complex carbs (rice, chapati, idli, dosa, millets).")
pdf.bullet("Breakfast Protein Rule", "Never eat plain idli/dosa/pongal alone - pair with 2-3 eggs, paneer, curd, or thick sambar.")
pdf.bullet("Cut Invisible Calories", "Swap sodas, packaged juices, cream biscuits, and fried snacks for water, neer mor (buttermilk), tender coconut water, roasted chana, or fruit. Watch excess cooking oil/ghee.")
pdf.bullet("Supplements", "Protein powder is optional for convenience; creatine is optional only with parent/doctor oversight; caffeine <= 3 mg/kg/day; fat burners & pre-workouts are banned.")

pdf.section_title("4. Sleep, Exam-Week Fallback & Medical Check")
pdf.bullet("Sleep (8-10 Hours/Night)", "Devices/gaming off ~45 min before bed. Short sleep spikes hunger and blunts recovery.")
pdf.bullet("Exam-Week Minimum Viable Week", "Drop to 2x/week (30-35 min full-body: Squat/Leg Press, Bench/Push-Up, Pulldown/Row) + 15-20 min daily walk. Never sacrifice sleep for workouts.")
pdf.bullet("Tracking (No Daily Obsession)", "Weigh 2-3x/week and use a 2-week rolling average; measure waist at navel every 2 weeks; log gym lifts.")
pdf.bullet("Step-0 Pediatrician Check", "Before starting, get blood pressure, growth-chart plotting (IAP 2015), fasting glucose/HbA1c, lipid panel, and liver enzymes checked. Pause fat loss and eat at maintenance if you notice stalled height growth, persistent fatigue, strength drops, or obsessive food thoughts.")

pdf.output("12_Week_Fitness_Playbook.pdf")
print("PDF generated successfully.")
