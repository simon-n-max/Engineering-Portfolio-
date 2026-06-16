import os
import urllib.parse
import flet as ft
import flet_video as fv
import flet_pdfview as fp

if hasattr(ft, "ImageFit"):
    IMAGE_FIT_CONTAIN = ft.ImageFit.CONTAIN
else:
    IMAGE_FIT_CONTAIN = "contain"

PROFILE_NAME = "Simon N Max"
PROFILE_USERNAME = "225009145_MAX"
PROFILE_ROLE = "Metallurgy Student"
PROFILE_EMAIL = "simonaishe@gmail.com"
PROFILE_IMAGE = "Profile_pic.jpg"
PROFILE_GITHUB = "https://github.com/simon-n-max/"
PROFILE_LINKEDIN = "https://www.linkedin.com/in/your-actual-profile/"

BG = "#0b0f12"
PANEL = "#141b22"
PANEL_2 = "#1b252f"
INK = "#f4f7f8"
STEEL = "#c8d1d8"
MUTED = "#91a0aa"
COPPER = "#d08345"
GOLD = "#f2b84b"
GREEN = "#7ea66a"
CYAN = "#67c7d8"
LINE = "#313c45"


def main(page: ft.Page):
    page.title = f"{PROFILE_NAME} Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.fonts = {
        "Times New Roman": "https://fonts.cdnfonts.com/css/times-new-roman"
    }
    page.theme = ft.Theme(color_scheme_seed=COPPER, font_family="Times New Roman")
    page.bgcolor = BG
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    page.window.min_width = 1100
    page.window.min_height = 750
    page.window.width = 1280
    page.window.height = 800

    active_key = "home"

    def snack(message: str):
        page.snack_bar = ft.SnackBar(ft.Text(message), open=True)
        page.update()

    def card(content, width=None):
        return ft.Container(
            content=content,
            width=width,
            padding=26,
            border_radius=8,
            bgcolor=PANEL,
            border=ft.Border(
                left=ft.BorderSide(1, LINE),
                top=ft.BorderSide(1, LINE),
                right=ft.BorderSide(1, LINE),
                bottom=ft.BorderSide(1, LINE),
            ),
        )

    def heading(title: str, subtitle: str):
        return ft.Column(
            [
                ft.Text(title, size=44, weight=ft.FontWeight.W_800, color=INK, text_align=ft.TextAlign.CENTER),
                ft.Container(width=110, height=5, bgcolor=COPPER, border_radius=2),
                ft.Text(subtitle, size=20, color=MUTED, text_align=ft.TextAlign.CENTER),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        )

    def chip(label: str, icon: str, color: str):
        return ft.Container(
            padding=ft.Padding(18, 13, 18, 13),
            border_radius=8,
            bgcolor=ft.Colors.with_opacity(0.12, color),
            border=ft.Border(
                left=ft.BorderSide(1, ft.Colors.with_opacity(0.35, color)),
                top=ft.BorderSide(1, ft.Colors.with_opacity(0.35, color)),
                right=ft.BorderSide(1, ft.Colors.with_opacity(0.35, color)),
                bottom=ft.BorderSide(1, ft.Colors.with_opacity(0.35, color)),
            ),
            content=ft.Row(
                [ft.Icon(icon, size=24, color=color), ft.Text(label, size=18, color=INK, weight=ft.FontWeight.W_600)],
                spacing=10,
                tight=True,
            ),
        )

    def shell(content):
        return ft.Container(
            expand=True,
            padding=ft.Padding(40, 42, 40, 42),
            content=ft.Column(
                [content],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=0,
            ),
        )

    def open_certificate(filename: str):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(base_dir, "assets", filename)

        if not os.path.exists(path):
            snack(f"NOT FOUND: {path}")
            return

        try:
            if os.name == "nt":
                os.startfile(path)
            elif os.name == "posix":
                import subprocess
                import sys
                opener = "open" if sys.platform == "darwin" else "xdg-open"
                subprocess.Popen([opener, path])
            else:
                page.launch_url("file:///" + urllib.parse.quote(path.replace("\\", "/")))
        except Exception as e:
            snack(f"Error opening certificate: {e}")

    def open_in_vscode(filename: str):
        import subprocess
        import sys

        base_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(base_dir, "assets", filename)

        if not os.path.exists(path):
            snack(f"NOT FOUND: {path}")
            return

        try:
            subprocess.Popen(["code", path], shell=(os.name == "nt"))
        except FileNotFoundError:
            snack(
                "VS Code command 'code' not found. Install VS Code and "
                "enable 'code' in your PATH (Shell Command: Install 'code' "
                "command in PATH)."
            )
            return
        except Exception as e:
            snack(f"ERROR opening VS Code: {e}")
            return

        try:
            if os.name == "nt":
                subprocess.Popen(f'start cmd /k python "{path}"', shell=True)
            elif sys.platform == "darwin":
                script = f'tell application "Terminal" to do script "python3 \\"{path}\\""'
                subprocess.Popen(["osascript", "-e", script])
            else:
                terminal_cmds = [
                    ["x-terminal-emulator", "-e", f'python3 "{path}"'],
                    ["gnome-terminal", "--", "python3", path],
                    ["xterm", "-e", f'python3 "{path}"'],
                ]
                for cmd in terminal_cmds:
                    try:
                        subprocess.Popen(cmd)
                        break
                    except FileNotFoundError:
                        continue
                else:
                    snack("No terminal emulator found to run the script.")
                    return

            snack(f"Opening '{filename}' in VS Code and running it in a terminal...")
        except Exception as e:
            snack(f"VS Code opened, but couldn't start terminal: {e}")

    def open_with_default_app(filename: str):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(base_dir, "assets", filename)

        if not os.path.exists(path):
            snack(f"NOT FOUND: {path}")
            return

        try:
            if os.name == "nt":
                os.startfile(path)
                snack(f"Opening '{filename}'...")
            elif os.name == "posix":
                import subprocess
                import sys
                opener = "open" if sys.platform == "darwin" else "xdg-open"
                subprocess.Popen([opener, path])
                snack(f"Opening '{filename}'...")
            else:
                page.launch_url("file:///" + urllib.parse.quote(path.replace("\\", "/")))
        except Exception as e:
            snack(f"ERROR: {e}")

    def contact_submit(_):
        if not name_field.value or not email_field.value or not message_field.value:
            snack("Please fill in your name, email, and message.")
            return
        snack(f"Thanks, {name_field.value}! Your message is ready.")
        name_field.value = ""
        email_field.value = ""
        message_field.value = ""
        page.update()

    skills = [
        ("Python", "Data processing, automation, and small engineering apps.", ft.Icons.TERMINAL, CYAN),
        ("Flet", "Interactive web interfaces built with Python.", ft.Icons.WEB_ASSET, COPPER),
        ("MATLAB", "Engineering calculations, plots, and simulations.", ft.Icons.AUTO_GRAPH, GOLD),
        ("HTML/CSS", "Responsive layouts and visual presentation.", ft.Icons.DESIGN_SERVICES, GREEN),
        ("Materials Science", "Phase diagrams, heat treatment, corrosion, and properties.", ft.Icons.SCIENCE, COPPER),
        ("GitHub", "Version control and project publishing.", ft.Icons.CODE, CYAN),
    ]

    GITHUB_REPO = "https://github.com/simon-n-max/engineering-portfolio"

    projects = [
        (
            "Banking System 1.0",
            "Python console application implementing balance checks, withdrawals, deposits, and money transfers with input validation.",
            ft.Icons.ACCOUNT_BALANCE,
            COPPER,
            "vscode",
            "banking system.py",
        ),
        (
            "Student Info Hub",
            "MATLAB App Designer application for managing and displaying student information through an interactive GUI.",
            ft.Icons.AUTO_GRAPH,
            GOLD,
            "open_app",
            "Student_Info_Hub.mlapp",
        ),
        (
            "Mining Safety Checklist App",
            "Expo + React Native + Firebase mobile app providing a digital safety inspection checklist for mining operations.",
            ft.Icons.FACT_CHECK,
            GREEN,
            "github",
            GITHUB_REPO,
        ),
    ]

    certificates = [
        ("MATLAB Onramp", "Fundamentals of MATLAB programming and workflows.", "MATLAB Onramp.pdf"),
        ("Simulink Onramp", "Introduction to model-based design with Simulink.", "Simulink Onramp.pdf"),
        ("Machine Learning", "Basic machine learning concepts in MATLAB.", "Machine Learning.pdf"),
        ("Explore Data with MATLAB Plots", "Data visualization and plot creation.", "Explore Data with MATLAB Plots.pdf"),
        ("Make and Manipulate Matrices", "Matrix creation and manipulation techniques.", "Make and Manipulate Matrices.pdf"),
        ("Calculations with Vectors and Matrices", "Vectorized calculations and matrix operations.", "Calculations with Vectors and Matrices.pdf"),
        ("The How and Why of Writing Functions", "Writing reusable MATLAB functions.", "The How and Why of Writing Functions.pdf"),
        ("MATLAB Desktop Tools and Troubleshooting Scripts", "Using desktop tools and debugging workflows.", "certificatMATLAB Desktop Tools and Troubleshooting Scripts.pdf"),
    ]

    timeline = [
        (
            "Week 1",
            "Set up the Expo project with React Native, configured Firebase Authentication and Firestore, and established the stack navigator for routing between the Login, Register, and dashboard screens.",
            "Completed",
        ),
        (
            "Week 2",
            "Built the Register and Login screens — wired up createUserWithEmailAndPassword and signInWithEmailAndPassword, wrote the Firestore setDoc call to store each user's name and role, and implemented the onAuthStateChanged listener for role-based routing.",
            "Completed",
        ),
        (
            "Week 3",
            "Developed the Worker Dashboard — implemented the clock-in/clock-out button, persisted shift state to the shifts Firestore collection, and built the live elapsed timer that resumes correctly if the app is closed mid-shift.",
            "Completed",
        ),
        (
            "Week 4",
            "Built the Checklist screen (ChecklistScreen.jsx) with three toggleable Switch components for Safety Helmet, Dust Mask, and Emergency Kit, a dynamic progress bar, an incomplete-submission warning banner, and Firestore write on submit.",
            "Completed",
        ),
        (
            "Week 5",
            "Contributed to the Supervisor Dashboard — fetching all users and checklists, grouping submissions by date, and implementing the absent worker detection logic using a Set of submitted userIds compared against the full worker list.",
            "Completed",
        ),
        (
            "Week 6",
            "Performed manual functional testing against FR-001 to FR-007, wrote expanded testing documentation for teammates, corrected JSON formatting in package.json, and verified submission timestamps in the Firebase console.",
            "Completed",
        ),
    ]

    github_commits = [
        ("Update ChecklistScreen.jsx", "Mining safety checklist UI — refined the checklist screen used for mining safety checks.", "10 hours ago"),
        ("docs: expand demo testing checklist", "Documentation — wrote clearer testing steps so teammates could verify the checklist feature before demos.", "5 days ago"),
        ("assets: add demo screen evidence placeholder", "Added placeholder evidence assets for the demo screen.", "5 days ago"),
        ("Update App.js", "General app-level updates and integration fixes.", "8 hours ago"),
        ("fix: restore package metadata JSON validity", "Corrected invalid JSON formatting in package.json to keep project configuration valid.", "last week"),
        ("Update .gitignore / package-lock.json", "Project configuration and dependency maintenance.", "9 hours ago"),
        ("Add comment in index.js for clarity", "Added explanatory comments to improve code readability for the team.", "8 hours ago"),
        ("Update README.md / app.json", "Updated project documentation and app configuration.", "10 hours ago"),
    ]

    blog_posts = [
        {
            "title": "Material Cost Calculation",
            "body": (
                "When comparing materials for a project, total cost is not just the unit price. "
                "It includes the quantity of each material needed, its price per unit, and any "
                "fixed overheads (transport, handling, processing). Writing this as a formula makes "
                "it easy to turn into code: loop over each material, multiply quantity by price, "
                "sum the results, then add overheads."
            ),
            "formula": "Total Cost = \u03a3 (Q\u1d62 \u00d7 P\u1d62) + Overheads   for i = 1 to n",
            "video": "https://youtu.be/lzjc_eEISe8",
        },
        {
            "title": "Iron-Carbon Phase Diagram Basics",
            "body": (
                "The iron-carbon phase diagram shows how the structure of steel changes with "
                "carbon content and temperature. Phases such as austenite, ferrite, and pearlite "
                "form at different temperature ranges, and this determines properties like "
                "hardness and ductility after cooling. Understanding this diagram is the basis "
                "for predicting how a cooling curve will behave."
            ),
            "formula": "",
            "video": "https://youtu.be/m0OtTtL96HI",
        },
        {
            "title": "Corrosion Rate Estimation",
            "body": (
                "Corrosion rate can be estimated from the mass lost by a sample over a known time "
                "and surface area. A simple version of this relationship divides mass loss by the "
                "product of density, area, and time, giving a rate that can be compared across "
                "samples and environments in a corrosion logbook."
            ),
            "formula": "Corrosion Rate = (Mass Loss) / (Density \u00d7 Area \u00d7 Time)",
            "video": "https://youtu.be/7AHMjFtpR18",
        },
    ]

    home_page = ft.Container(
        expand=True,
        padding=ft.Padding(40, 42, 40, 42),
        content=ft.Column(
            [
                ft.Column(
                    [
                        heading("About Me", "Engineering curiosity with a programmer's toolkit."),
                        card(
                            ft.Column(
                                [
                                    ft.Container(
                                        height=340,
                                        border_radius=8,
                                        bgcolor=PANEL_2,
                                        alignment=ft.Alignment(0, 0),
                                        content=ft.Column(
                                            [
                                                ft.CircleAvatar(
                                                    foreground_image_src=PROFILE_IMAGE,
                                                    radius=120,
                                                    bgcolor=PANEL,
                                                ),
                                                ft.Text(PROFILE_NAME, size=21, color=INK, weight=ft.FontWeight.W_800),
                                                ft.Text("Metallurgy Student 225009145", size=15, color=MUTED),
                                            ],
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            spacing=12,
                                        ),
                                    ),
                                    ft.Text("Current Focus", size=28, weight=ft.FontWeight.W_800, color=INK),
                                    ft.Text(
                                        "Building small software tools that make metallurgy concepts easier to calculate, compare, and present.",
                                        size=18,
                                        color=MUTED,
                                    ),
                                ],
                                spacing=14,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            width=600,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text(
                                        "I am a metallurgy second year student interested in computer programming because both fields reward clear thinking. In metallurgy, I study structure, properties, and processing. In programming, I turn those ideas into useful tools and visual interfaces.",
                                        size=24,
                                        color=STEEL,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    ft.Text(
                                        "This portfolio is designed to show both sides: materials engineering knowledge and practical software skill.",
                                        size=19,
                                        color=MUTED,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                ],
                                spacing=12,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            width=1120,
                        ),
                    ],
                    spacing=22,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),

                ft.Container(height=1, bgcolor=LINE, margin=ft.Margin(0, 30, 0, 30)),

                ft.Column(
                    [
                        ft.Container(
                            width=140,
                            height=140,
                            content=ft.Image(src="unam logo.jpeg", fit=IMAGE_FIT_CONTAIN),
                        ),
                        ft.Text(PROFILE_ROLE, size=52, weight=ft.FontWeight.W_900, color=INK),
                        ft.Text(
                            "I study metals, heat treatment, corrosion, and material properties, then use programming to build tools that explain and visualize engineering ideas.",
                            size=20,
                            color=STEEL,
                        ),
                        ft.Row(
                            [
                                ft.FilledButton("Open Projects", icon=ft.Icons.WORK, on_click=lambda _: show_page("projects")),
                                ft.OutlinedButton("Contact", icon=ft.Icons.EMAIL, on_click=lambda _: show_page("contact")),
                            ],
                            spacing=12,
                            wrap=True,
                        ),
                        ft.Row(
                            [
                                card(ft.Column([ft.Text("Fe-C", size=30, weight=ft.FontWeight.W_800), ft.Text("Phase thinking", size=16, color=MUTED)], spacing=5), width=220),
                                card(ft.Column([ft.Text("Python", size=30, weight=ft.FontWeight.W_800), ft.Text("Code experiments", size=16, color=MUTED)], spacing=5), width=220),
                                card(ft.Column([ft.Text("Lab + UI", size=30, weight=ft.FontWeight.W_800), ft.Text("Useful tools", size=16, color=MUTED)], spacing=5), width=220),
                            ],
                            spacing=12,
                            wrap=True,
                        ),
                    ],
                    spacing=20,
                ),
            ],
            spacing=0,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    skills_page = shell(
        ft.Column(
            [
                heading("Skills", "Tools for turning engineering ideas into working software."),
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            col={"sm": 12, "md": 6, "lg": 4},
                            content=card(
                                ft.Column(
                                    [
                                        ft.Icon(icon, color=color, size=48),
                                        ft.Text(title, size=25, weight=ft.FontWeight.W_800, color=INK),
                                        ft.Text(desc, size=17, color=MUTED),
                                    ],
                                    spacing=10,
                                )
                            ),
                        )
                        for title, desc, icon, color in skills
                    ],
                    spacing=14,
                    run_spacing=14,
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    projects_page = shell(
        ft.Column(
            [
                heading("Projects", "Semester projects from Computer Programming I — open, run, or view source."),
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=card(
                                ft.Column(
                                    [
                                        ft.Icon(icon, color=color, size=54),
                                        ft.Text(title, size=25, weight=ft.FontWeight.W_800, color=INK),
                                        ft.Text(desc, size=17, color=MUTED),
                                        (
                                            ft.OutlinedButton(
                                                "Open in VS Code",
                                                icon=ft.Icons.CODE,
                                                on_click=lambda _, target=target: open_in_vscode(target),
                                            )
                                            if action == "vscode"
                                            else ft.OutlinedButton(
                                                "Open App",
                                                icon=ft.Icons.LAUNCH,
                                                on_click=lambda _, target=target: open_with_default_app(target),
                                            )
                                            if action == "open_app"
                                            else ft.OutlinedButton(
                                                "View on GitHub",
                                                icon=ft.Icons.OPEN_IN_NEW,
                                                url=target,
                                            )
                                        ),
                                    ],
                                    spacing=12,
                                )
                            ),
                        )
                        for title, desc, icon, color, action, target in projects
                    ],
                    spacing=14,
                    run_spacing=14,
                ),
                ft.Text(
                    "Note: 'Open in VS Code' and 'Open App' launch local files on this computer "
                    "and require VS Code (with the 'code' command in PATH) or MATLAB to be installed.",
                    size=14,
                    color=MUTED,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    def certificate_path(filename: str):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_dir, "assets", filename)

    certificate_title = ft.Text(
        certificates[0][0],
        size=26,
        weight=ft.FontWeight.W_800,
        color=INK,
    )
    certificate_preview = ft.Container(
        height=720,
        border_radius=8,
        bgcolor=PANEL_2,
        border=ft.Border(
            left=ft.BorderSide(1, LINE),
            top=ft.BorderSide(1, LINE),
            right=ft.BorderSide(1, LINE),
            bottom=ft.BorderSide(1, LINE),
        ),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=fp.PdfColumn(
            src=certificate_path(certificates[0][2]),
            enable_zoom=False,
            dpi=180,
            fitImage=ft.BoxFit.CONTAIN if hasattr(ft, "BoxFit") else "contain",
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        ),
    )

    def show_certificate(title: str, filename: str):
        path = certificate_path(filename)

        if not os.path.exists(path):
            snack(f"NOT FOUND: {path}")
            return

        certificate_title.value = title
        certificate_preview.content = fp.PdfColumn(
            src=path,
            enable_zoom=False,
            dpi=180,
            fitImage=ft.BoxFit.CONTAIN if hasattr(ft, "BoxFit") else "contain",
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        )
        page.update()

    matlab_page = shell(
        ft.Column(
            [
                heading("MATLAB Certificates", "Technical milestones that support engineering computation."),
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=card(
                                ft.Column(
                                    [
                                        ft.Icon(ft.Icons.MILITARY_TECH, color=GOLD, size=52),
                                        ft.Text(title, size=24, weight=ft.FontWeight.W_800, color=INK),
                                        ft.Text(desc, size=17, color=MUTED),
                                        ft.FilledButton(
                                            "View Certificate",
                                            icon=ft.Icons.PICTURE_AS_PDF,
                                            on_click=lambda e, cert_title=title, filename=file_name: show_certificate(cert_title, filename),
                                            style=ft.ButtonStyle(bgcolor=COPPER),
                                        ),
                                    ],
                                    spacing=12,
                                )
                            ),
                        )
                        for title, desc, file_name in certificates
                    ],
                    spacing=14,
                    run_spacing=14,
                ),
                card(
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(ft.Icons.PICTURE_AS_PDF, color=COPPER, size=30),
                                    certificate_title,
                                ],
                                spacing=12,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            certificate_preview,
                        ],
                        spacing=16,
                    ),
                    width=1120,
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    github_page = shell(
        ft.Column(
            [
                heading("GitHub Evidence", "Commit history, contributions, and impact on the group project."),

                card(
                    ft.Column(
                        [
                            ft.Text("Commit History", size=24, weight=ft.FontWeight.W_800, color=INK),
                            ft.Text(
                                "Screenshot of GitHub contributor activity (Insights > Contributors).",
                                size=16,
                                color=MUTED,
                            ),
                            ft.Container(
                                height=240,
                                border_radius=8,
                                bgcolor=PANEL_2,
                                alignment=ft.Alignment(0, 0),
                                content=ft.Image(
                                    src="github_commits.png",
                                    fit=IMAGE_FIT_CONTAIN,
                                    error_content=ft.Column(
                                        [
                                            ft.Icon(ft.Icons.IMAGE, color=MUTED, size=48),
                                            ft.Text(
                                                "Place your commit history screenshot here as 'github_commits.png' in the assets folder.",
                                                size=14,
                                                color=MUTED,
                                                text_align=ft.TextAlign.CENTER,
                                            ),
                                        ],
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=8,
                                    ),
                                ),
                            ),
                            ft.Row(
                                [
                                    chip("12 commits (last 3 months)", ft.Icons.COMMIT, COPPER),
                                    chip("Rank #2 contributor", ft.Icons.LEADERBOARD, GOLD),
                                    chip("simon-n-max", ft.Icons.PERSON, CYAN),
                                ],
                                spacing=12,
                                wrap=True,
                            ),
                            ft.FilledButton("Visit GitHub Repository", icon=ft.Icons.OPEN_IN_NEW, url=PROFILE_GITHUB),
                        ],
                        spacing=14,
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                    ),
                    width=1120,
                ),

                card(
                    ft.Column(
                        [
                            ft.Text("Commit Log", size=24, weight=ft.FontWeight.W_800, color=INK),
                            ft.Column(
                                [
                                    ft.Container(
                                        padding=14,
                                        border_radius=8,
                                        bgcolor=PANEL_2,
                                        content=ft.Column(
                                            [
                                                ft.Row(
                                                    [
                                                        ft.Icon(ft.Icons.COMMIT, color=COPPER, size=20),
                                                        ft.Text(commit_title, size=17, weight=ft.FontWeight.W_700, color=INK),
                                                        ft.Container(expand=True),
                                                        ft.Text(when, size=13, color=MUTED),
                                                    ],
                                                    spacing=10,
                                                ),
                                                ft.Text(desc, size=15, color=STEEL),
                                            ],
                                            spacing=6,
                                        ),
                                    )
                                    for commit_title, desc, when in github_commits
                                ],
                                spacing=10,
                            ),
                        ],
                        spacing=14,
                    ),
                    width=1120,
                ),

                card(
                    ft.Column(
                        [
                            ft.Text("Pull Requests & Reviews", size=24, weight=ft.FontWeight.W_800, color=INK),
                            ft.Text(
                                "List the pull requests you opened, the features they introduced, "
                                "any code reviews you performed for teammates, and merges you completed. "
                                "Add each entry as a short bullet with a brief description.",
                                size=16,
                                color=MUTED,
                            ),
                            ft.Container(
                                padding=16,
                                border_radius=8,
                                bgcolor=PANEL_2,
                                content=ft.Text(
                                    "e.g. 'PR #12: Update ChecklistScreen.jsx — improved layout of the mining "
                                    "safety checklist for better readability on mobile. Reviewed by teammate, merged into main.'",
                                    size=15,
                                    color=MUTED,
                                    italic=True,
                                ),
                            ),
                        ],
                        spacing=12,
                    ),
                    width=1120,
                ),

                card(
                    ft.Column(
                        [
                            ft.Text("Impact Summary", size=24, weight=ft.FontWeight.W_800, color=INK),
                            ft.Text(
                                "My contributions focused on the Mining module's safety checklist feature "
                                "(ChecklistScreen.jsx), which gives users a structured interface for completing "
                                "mining safety checks within the app. I worked on updates and refinements to this "
                                "screen to improve its functionality and usability for end users.",
                                size=17,
                                color=STEEL,
                            ),
                            ft.Text(
                                "Alongside this, I expanded the project's testing documentation, writing clearer "
                                "testing steps so other team members could verify the checklist feature worked "
                                "correctly before demos. I also contributed maintenance fixes, such as correcting "
                                "JSON metadata formatting in package.json to keep the project configuration valid, "
                                "along with general updates to App.js, .gitignore, and dependency files to keep the "
                                "codebase clean and consistent for the team.",
                                size=17,
                                color=STEEL,
                            ),
                            ft.Text(
                                "Across the project period (Mar 7 - Jun 7, 2026), I made 12 commits to the main "
                                "repository, ranking #2 among contributors for that period, with changes spanning "
                                "the Mining safety checklist UI, project documentation, and configuration files.",
                                size=17,
                                color=STEEL,
                            ),
                        ],
                        spacing=12,
                    ),
                    width=1120,
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    school_page = shell(
        ft.Column(
            [
                heading("School", "Where knowledge and engineering come together."),
                card(
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Container(
                                        width=100,
                                        height=100,
                                        border_radius=12,
                                        bgcolor=ft.Colors.WHITE,
                                        alignment=ft.Alignment(0, 0),
                                        content=ft.Image(
                                            src="unam logo.jpeg",
                                            width=90,
                                            height=90,
                                            fit=IMAGE_FIT_CONTAIN,
                                        ),
                                    ),
                                    ft.Column(
                                        [
                                            ft.Text("University of Namibia", size=32, weight=ft.FontWeight.W_800, color=INK),
                                            ft.Text("Jose Eduardo Engineering Campus", size=20, color=COPPER, weight=ft.FontWeight.W_600),
                                            ft.Text("Bachelor of Engineering — Metallurgy", size=17, color=MUTED),
                                        ],
                                        spacing=6,
                                        expand=True,
                                    ),
                                ],
                                spacing=24,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Container(height=1, bgcolor=LINE),
                            ft.Row(
                                [
                                    ft.Container(
                                        expand=True,
                                        padding=16,
                                        border_radius=8,
                                        bgcolor=ft.Colors.with_opacity(0.10, COPPER),
                                        content=ft.Column(
                                            [
                                                ft.Icon(ft.Icons.LOCATION_ON, color=COPPER, size=28),
                                                ft.Text("Location", size=15, color=MUTED),
                                                ft.Text("Ongwediva Constituency,\nOshana Region", size=18, color=INK, weight=ft.FontWeight.W_700, text_align=ft.TextAlign.CENTER),
                                            ],
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                        ),
                                    ),
                                    ft.Container(
                                        expand=True,
                                        padding=16,
                                        border_radius=8,
                                        bgcolor=ft.Colors.with_opacity(0.10, CYAN),
                                        content=ft.Column(
                                            [
                                                ft.Icon(ft.Icons.SCIENCE, color=CYAN, size=28),
                                                ft.Text("Faculty", size=15, color=MUTED),
                                                ft.Text("Faculty of Engineering", size=18, color=INK, weight=ft.FontWeight.W_700, text_align=ft.TextAlign.CENTER),
                                            ],
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                        ),
                                    ),
                                    ft.Container(
                                        expand=True,
                                        padding=16,
                                        border_radius=8,
                                        bgcolor=ft.Colors.with_opacity(0.10, GREEN),
                                        content=ft.Column(
                                            [
                                                ft.Icon(ft.Icons.VERIFIED, color=GREEN, size=28),
                                                ft.Text("Status", size=15, color=MUTED),
                                                ft.Text("Currently Enrolled", size=18, color=INK, weight=ft.FontWeight.W_700, text_align=ft.TextAlign.CENTER),
                                            ],
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                            spacing=6,
                                        ),
                                    ),
                                ],
                                spacing=14,
                            ),
                        ],
                        spacing=20,
                    ),
                    width=1000,
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    timeline_page = shell(
        ft.Column(
            [
                heading("Timeline", "My individual contributions to the mining safety app over 6 weeks."),
                card(
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Container(
                                        width=86,
                                        padding=ft.Padding(0, 12, 0, 12),
                                        bgcolor=ft.Colors.with_opacity(0.14, COPPER),
                                        border_radius=8,
                                        alignment=ft.Alignment(0, 0),
                                        content=ft.Text(week, size=19, color=COPPER, weight=ft.FontWeight.W_800),
                                    ),
                                    ft.Column(
                                        [
                                            ft.Text(subtitle, size=19, color=STEEL, weight=ft.FontWeight.W_600),
                                            ft.Text("Progress: " + status, size=14, color=GOLD),
                                        ],
                                        spacing=6,
                                        expand=True,
                                    ),
                                ],
                                spacing=14,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            )
                            for week, subtitle, status in timeline
                        ],
                        spacing=12,
                    ),
                    width=1120,
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    def blog_post_card(post):
        children = [
            ft.Text(post["title"], size=25, weight=ft.FontWeight.W_800, color=INK),
            ft.Text(post["body"], size=17, color=STEEL),
        ]

        if post["formula"]:
            children.append(
                ft.Container(
                    padding=16,
                    border_radius=8,
                    bgcolor=PANEL_2,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Text(
                        post["formula"],
                        size=20,
                        color=GOLD,
                        weight=ft.FontWeight.W_700,
                        text_align=ft.TextAlign.CENTER,
                    ),
                )
            )

        if post.get("video"):
            children.append(
                ft.Container(
                    height=200,
                    border_radius=8,
                    bgcolor=PANEL_2,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        [
                            ft.Icon(ft.Icons.PLAY_CIRCLE, color=COPPER, size=44),
                            ft.Text(
                                "Watch a supporting explainer video for this concept.",
                                size=14,
                                color=MUTED,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.FilledButton(
                                "Watch Video",
                                icon=ft.Icons.OPEN_IN_NEW,
                                url=post["video"],
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10,
                    ),
                )
            )
        else:
            children.append(
                ft.Container(
                    height=200,
                    border_radius=8,
                    bgcolor=PANEL_2,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Column(
                        [
                            ft.Icon(ft.Icons.PLAY_CIRCLE, color=MUTED, size=44),
                            ft.Text(
                                "Video placeholder — replace with an embedded explainer video link for this concept.",
                                size=14,
                                color=MUTED,
                                text_align=ft.TextAlign.CENTER,
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=8,
                    ),
                )
            )

        return card(ft.Column(children, spacing=14), width=1120)

    def blog_tab_style(is_active: bool):
        return ft.ButtonStyle(
            color=INK,
            bgcolor=ft.Colors.with_opacity(0.22, COPPER) if is_active else ft.Colors.TRANSPARENT,
            shape=ft.RoundedRectangleBorder(radius=8),
            padding=ft.Padding(22, 18, 22, 18),
            text_style=ft.TextStyle(size=18, weight=ft.FontWeight.W_800),
        )

    blog_content = ft.Column([], spacing=22, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    blog_tab_buttons = {}

    technical_blog_content = ft.Column(
        [blog_post_card(post) for post in blog_posts],
        spacing=22,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )

    personal_blog_content = ft.Column(
        [
            card(
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Icon(ft.Icons.PERSON, color=CYAN, size=30),
                                ft.Text("My Personal Blog", size=28, weight=ft.FontWeight.W_800, color=INK),
                            ],
                            spacing=12,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.Text(
                            "This section records my contribution to the group project and shows the demo video evidence for the work I helped build.",
                            size=18,
                            color=STEEL,
                        ),
                    ],
                    spacing=12,
                ),
                width=1120,
            ),
            card(
                ft.Column(
                    [
                        ft.Text(f"Demo Video - {PROFILE_USERNAME}", size=26, weight=ft.FontWeight.W_800, color=INK),
                        ft.Container(
                            height=620,
                            border_radius=8,
                            bgcolor=PANEL_2,
                            border=ft.Border(
                                left=ft.BorderSide(1, LINE),
                                top=ft.BorderSide(1, LINE),
                                right=ft.BorderSide(1, LINE),
                                bottom=ft.BorderSide(1, LINE),
                            ),
                            alignment=ft.Alignment(0, 0),
                            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                            content=fv.Video(
                                playlist=[fv.VideoMedia("demo.vid.MOV")],
                                title=f"{PROFILE_USERNAME} Demo Video",
                                fit=ft.BoxFit.CONTAIN if hasattr(ft, "BoxFit") else "contain",
                                fill_color=BG,
                                autoplay=False,
                                volume=100,
                                expand=True,
                            ),
                        ),
                    ],
                    spacing=16,
                ),
                width=1120,
            ),
            card(
                ft.Column(
                    [
                        ft.Text("What I Contributed", size=26, weight=ft.FontWeight.W_800, color=INK),
                        ft.Text(
                            "I contributed to the Mining Safety Checklist App by working on checklist functionality, testing documentation, and project configuration updates. My work helped make the safety-check workflow clearer, easier to verify, and better prepared for demonstration.",
                            size=18,
                            color=STEEL,
                        ),
                        ft.Row(
                            [
                                chip("Checklist UI", ft.Icons.FACT_CHECK, GREEN),
                                chip("Testing Docs", ft.Icons.DESCRIPTION, CYAN),
                                chip("Config Fixes", ft.Icons.SETTINGS, GOLD),
                            ],
                            spacing=12,
                            wrap=True,
                        ),
                    ],
                    spacing=14,
                ),
                width=1120,
            ),
        ],
        spacing=22,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )

    def show_blog_tab(key: str):
        blog_content.controls.clear()
        blog_content.controls.append(technical_blog_content if key == "technical" else personal_blog_content)
        for tab_key, button in blog_tab_buttons.items():
            button.style = blog_tab_style(tab_key == key)
        page.update()

    def make_blog_tab(label: str, key: str, icon: str):
        button = ft.TextButton(
            label,
            icon=icon,
            style=blog_tab_style(key == "technical"),
            on_click=lambda _, tab_key=key: show_blog_tab(tab_key),
        )
        blog_tab_buttons[key] = button
        return button

    blog_tabs = ft.Row(
        [
            make_blog_tab("Technical Blog", "technical", ft.Icons.ARTICLE),
            make_blog_tab("My Personal Blog", "personal", ft.Icons.PERSON),
        ],
        spacing=18,
        wrap=True,
    )
    blog_content.controls.append(technical_blog_content)

    blog_page = shell(
        ft.Column(
            [
                heading("Blog", "Technical concepts and my personal project journey."),
                ft.Container(width=1120, content=blog_tabs),
                ft.Container(width=1120, height=1, bgcolor=LINE),
                blog_content,
            ],
            spacing=24,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    name_field = ft.TextField(label="Your Name", text_size=18, border_radius=8)
    email_field = ft.TextField(label="Your Email", text_size=18, border_radius=8)
    message_field = ft.TextField(label="Your Message", text_size=18, multiline=True, min_lines=6, max_lines=8, border_radius=8)

    contact_page = shell(
        ft.Column(
            [
                heading("Contact", "Send a quick note about code, materials, or collaboration."),
                card(
                    ft.Column(
                        [
                            name_field,
                            email_field,
                            message_field,
                            ft.Row(
                                [
                                    ft.FilledButton("Send Message", icon=ft.Icons.SEND, on_click=contact_submit),
                                    ft.OutlinedButton("Back Home", icon=ft.Icons.HOME, on_click=lambda _: show_page("home")),
                                ],
                                spacing=12,
                                wrap=True,
                            ),
                        ],
                        spacing=14,
                    ),
                    width=980,
                ),
            ],
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    pages = {
        "home": home_page,
        "skills": skills_page,
        "projects": projects_page,
        "matlab": matlab_page,
        "github": github_page,
        "school": school_page,
        "timeline": timeline_page,
        "blog": blog_page,
        "contact": contact_page,
    }

    page_host = ft.Column([], expand=True, alignment=ft.MainAxisAlignment.CENTER)
    nav_buttons = {}

    def nav_style(is_active: bool):
        return ft.ButtonStyle(
            color=INK,
            bgcolor=ft.Colors.with_opacity(0.20, COPPER) if is_active else ft.Colors.TRANSPARENT,
            shape=ft.RoundedRectangleBorder(radius=8),
            text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_700),
            padding=ft.Padding(10, 10, 10, 10),
        )

    def set_nav_styles():
        for key, button in nav_buttons.items():
            button.style = nav_style(key == active_key)

    def show_page(key: str):
        nonlocal active_key
        active_key = key
        page_host.controls.clear()
        page_host.controls.append(pages[key])
        set_nav_styles()
        page.update()

    def make_nav(label: str, key: str, icon: str):
        button = ft.TextButton(label, icon=icon, style=nav_style(key == active_key), on_click=lambda _, page_key=key: show_page(page_key))
        nav_buttons[key] = button
        return button

    nav_items = [
        ("Home", "home", ft.Icons.HOME),
        ("Skills", "skills", ft.Icons.BUILD),
        ("Projects", "projects", ft.Icons.WORK),
        ("MATLAB", "matlab", ft.Icons.AUTO_GRAPH),
        ("GitHub", "github", ft.Icons.CODE),
        ("School", "school", ft.Icons.SCHOOL),
        ("Timeline", "timeline", ft.Icons.TIMELINE),
        ("Blog", "blog", ft.Icons.ARTICLE),
        ("Contact", "contact", ft.Icons.EMAIL),
    ]

    desktop_nav = ft.Row([make_nav(label, key, icon) for label, key, icon in nav_items], spacing=2, wrap=True)
    mobile_nav = ft.PopupMenuButton(
        icon=ft.Icons.MENU,
        tooltip="Open pages",
        items=[
            ft.PopupMenuItem(
                content=ft.Row([ft.Icon(icon, size=18, color=COPPER), ft.Text(label)], spacing=10, tight=True),
                on_click=lambda _, page_key=key: show_page(page_key),
            )
            for label, key, icon in nav_items
        ],
    )

    def update_nav_visibility(_=None):
        width = page.width or 1200
        desktop_nav.visible = width >= 1000
        mobile_nav.visible = width < 1000
        page.update()

    page.on_resize = update_nav_visibility

    page.appbar = ft.AppBar(
        toolbar_height=70,
        title=ft.Row(
            [
                ft.Container(
                    width=44,
                    height=44,
                    border_radius=8,
                    bgcolor=COPPER,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    alignment=ft.Alignment(0, 0),
                    content=ft.Image(
                        src="unam logo.jpeg",
                        width=44,
                        height=44,
                        fit=ft.ImageFit.COVER if hasattr(ft, "ImageFit") else "cover",
                    ),
                ),
                ft.Text(f"{PROFILE_NAME}", size=18, color=INK, weight=ft.FontWeight.W_800),
            ],
            spacing=10,
            tight=True,
        ),
        bgcolor=BG,
        actions=[desktop_nav, mobile_nav],
    )

    page.add(
        ft.Container(
            height=8,
            gradient=ft.LinearGradient(
                colors=[COPPER, GOLD, GREEN, CYAN],
                begin=ft.Alignment(-1, 0),
                end=ft.Alignment(1, 0),
            ),
        ),
        page_host,
        ft.Container(
            padding=ft.Padding(40, 18, 40, 18),
            border=ft.Border(top=ft.BorderSide(1, LINE)),
            content=ft.Text("2026 Simon N Max | Metallurgy student portfolio built with Flet", color=MUTED, size=16),
        ),
    )
    show_page("home")
    update_nav_visibility()


if __name__ == "__main__":
    print(f"Launching portfolio app from: {__file__}")
    is_deployed = "PORT" in os.environ
    if is_deployed:
        ft.run(
            main,
            view=ft.AppView.WEB_BROWSER,
            port=int(os.environ.get("PORT", 8550)),
            host="0.0.0.0",
            assets_dir="assets",
        )
    else:
        ft.run(
            main,
            view=ft.AppView.FLET_APP,
            assets_dir="assets",
        )
