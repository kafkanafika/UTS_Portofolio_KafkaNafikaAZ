from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash
)
import json
import os
from functools import wraps

app = Flask(__name__)

app.secret_key = "kunci-rahasia-portfolio-2026"

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# ==============================
# MEMBACA DATA PORTFOLIO
# ==============================

def get_portfolio():
    file_path = os.path.join(
        os.path.dirname(__file__),
        "data",
        "portfolio.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# ==============================
# MENYIMPAN DATA PORTFOLIO
# ==============================

def save_portfolio(data):
    file_path = os.path.join(
        os.path.dirname(__file__),
        "data",
        "portfolio.json"
    )

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# ==============================
# LOGIN REQUIRED
# ==============================

def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "admin" not in session:
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return wrapper


# ==============================
# HALAMAN PUBLIK
# ==============================

@app.route("/")
def index():
    portfolio = get_portfolio()

    return render_template(
        "index.html",
        data=portfolio
    )


# ==============================
# LOGIN
# ==============================

@app.route("/login", methods=["GET", "POST"])
def login():

    if "admin" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin"] = username
            flash("Login berhasil!", "success")

            return redirect(url_for("dashboard"))

        flash("Username atau password salah!", "error")

    return render_template("login.html")


# ==============================
# DASHBOARD
# ==============================

@app.route("/dashboard")
@login_required
def dashboard():
    portfolio = get_portfolio()

    return render_template(
        "dashboard.html",
        data=portfolio
    )


# ==================================================
# CRUD SKILLS
# ==================================================

# READ SKILLS

@app.route("/dashboard/skills")
@login_required
def manage_skills():
    portfolio = get_portfolio()

    return render_template(
        "skills.html",
        data=portfolio,
        edit_mode=False
    )


# CREATE SKILL

@app.route("/dashboard/skills/add", methods=["POST"])
@login_required
def add_skill():

    category_name = request.form.get("category", "").strip()
    skill_name = request.form.get("skill", "").strip()

    if not category_name or not skill_name:
        flash("Kategori dan nama skill wajib diisi.", "error")
        return redirect(url_for("manage_skills"))

    portfolio = get_portfolio()
    skills = portfolio["skills"]

    category = next(
        (
            item for item in skills
            if item["category"].lower() == category_name.lower()
        ),
        None
    )

    if category:
        if any(
            item.lower() == skill_name.lower()
            for item in category["items"]
        ):
            flash("Skill tersebut sudah tersedia.", "error")
            return redirect(url_for("manage_skills"))

        category["items"].append(skill_name)

    else:
        skills.append({
            "category": category_name,
            "items": [skill_name]
        })

    save_portfolio(portfolio)

    flash("Skill berhasil ditambahkan!", "success")

    return redirect(url_for("manage_skills"))


# UPDATE SKILL

@app.route(
    "/dashboard/skills/edit/<int:category_index>/<int:skill_index>",
    methods=["GET", "POST"]
)
@login_required
def edit_skill(category_index, skill_index):

    portfolio = get_portfolio()
    skills = portfolio["skills"]

    if (
        category_index < 0
        or category_index >= len(skills)
        or skill_index < 0
        or skill_index >= len(skills[category_index]["items"])
    ):
        flash("Data skill tidak ditemukan.", "error")
        return redirect(url_for("manage_skills"))

    old_category = skills[category_index]["category"]
    old_skill = skills[category_index]["items"][skill_index]

    if request.method == "POST":

        new_category = request.form.get("category", "").strip()
        new_skill = request.form.get("skill", "").strip()

        if not new_category or not new_skill:
            flash("Kategori dan nama skill wajib diisi.", "error")

            return redirect(
                url_for(
                    "edit_skill",
                    category_index=category_index,
                    skill_index=skill_index
                )
            )

        # Mencari kategori tujuan
        target_category = next(
            (
                item for item in skills
                if item["category"].lower() == new_category.lower()
            ),
            None
        )

        # Memeriksa skill duplikat
        if target_category:
            duplicate = any(
                item.lower() == new_skill.lower()
                for index, item in enumerate(target_category["items"])
                if not (
                    target_category is skills[category_index]
                    and index == skill_index
                )
            )

            if duplicate:
                flash("Skill tersebut sudah tersedia di kategori tujuan.", "error")

                return redirect(
                    url_for(
                        "edit_skill",
                        category_index=category_index,
                        skill_index=skill_index
                    )
                )

        # Menghapus skill lama
        skills[category_index]["items"].pop(skill_index)

        # Menghapus kategori lama jika kosong
        if not skills[category_index]["items"]:
            skills.pop(category_index)

        # Mencari kembali kategori tujuan
        target_category = next(
            (
                item for item in skills
                if item["category"].lower() == new_category.lower()
            ),
            None
        )

        if target_category:
            target_category["items"].append(new_skill)

        else:
            skills.append({
                "category": new_category,
                "items": [new_skill]
            })

        save_portfolio(portfolio)

        flash("Skill berhasil diperbarui!", "success")

        return redirect(url_for("manage_skills"))

    return render_template(
        "skills.html",
        data=portfolio,
        edit_mode=True,
        edit_data={
            "category": old_category,
            "skill": old_skill
        },
        category_index=category_index,
        skill_index=skill_index
    )


# DELETE SKILL

@app.route(
    "/dashboard/skills/delete/<int:category_index>/<int:skill_index>",
    methods=["POST"]
)
@login_required
def delete_skill(category_index, skill_index):

    portfolio = get_portfolio()
    skills = portfolio["skills"]

    if (
        category_index < 0
        or category_index >= len(skills)
        or skill_index < 0
        or skill_index >= len(skills[category_index]["items"])
    ):
        flash("Data skill tidak ditemukan.", "error")
        return redirect(url_for("manage_skills"))

    skills[category_index]["items"].pop(skill_index)

    # Menghapus kategori jika tidak memiliki skill
    skills[:] = [
        item for item in skills
        if item["items"]
    ]

    save_portfolio(portfolio)

    flash("Skill berhasil dihapus!", "success")

    return redirect(url_for("manage_skills"))


# ==================================================
# CRUD PROJECTS
# ==================================================

# READ PROJECTS

@app.route("/dashboard/projects")
@login_required
def manage_projects():
    data = get_portfolio()

    return render_template(
        "projects.html",
        data=data,
        edit_mode=False
    )


# CREATE PROJECT

@app.route("/dashboard/projects/add", methods=["POST"])
@login_required
def add_project():

    data = get_portfolio()

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    tech_stack = request.form.get("techStack", "").strip()

    if not title or not description:
        flash("Judul dan deskripsi project wajib diisi.", "error")
        return redirect(url_for("manage_projects"))

    new_id = max(
        [project.get("id", 0) for project in data["projects"]],
        default=0
    ) + 1

    data["projects"].append({
        "id": new_id,
        "title": title,
        "description": description,
        "techStack": [
            item.strip()
            for item in tech_stack.split(",")
            if item.strip()
        ]
    })

    save_portfolio(data)

    flash("Project berhasil ditambahkan!", "success")

    return redirect(url_for("manage_projects"))


# UPDATE PROJECT

@app.route(
    "/dashboard/projects/edit/<int:project_id>",
    methods=["GET", "POST"]
)
@login_required
def edit_project(project_id):

    data = get_portfolio()

    project = next(
        (
            item for item in data["projects"]
            if item.get("id") == project_id
        ),
        None
    )

    if project is None:
        flash("Project tidak ditemukan.", "error")
        return redirect(url_for("manage_projects"))

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        tech_stack = request.form.get("techStack", "").strip()

        if not title or not description:
            flash("Judul dan deskripsi wajib diisi.", "error")

            return redirect(
                url_for("edit_project", project_id=project_id)
            )

        project["title"] = title
        project["description"] = description
        project["techStack"] = [
            item.strip()
            for item in tech_stack.split(",")
            if item.strip()
        ]

        save_portfolio(data)

        flash("Project berhasil diperbarui!", "success")

        return redirect(url_for("manage_projects"))

    return render_template(
        "projects.html",
        data=data,
        edit_mode=True,
        edit_project=project
    )


# DELETE PROJECT

@app.route(
    "/dashboard/projects/delete/<int:project_id>",
    methods=["POST"]
)
@login_required
def delete_project(project_id):

    data = get_portfolio()

    original_count = len(data["projects"])

    data["projects"] = [
        project for project in data["projects"]
        if project.get("id") != project_id
    ]

    if len(data["projects"]) == original_count:
        flash("Project tidak ditemukan.", "error")

    else:
        save_portfolio(data)
        flash("Project berhasil dihapus!", "success")

    return redirect(url_for("manage_projects"))


# ==================================================
# CRUD EDUCATION
# ==================================================

# READ EDUCATION

@app.route("/dashboard/education")
@login_required
def manage_education():
    data = get_portfolio()

    return render_template(
        "education.html",
        data=data,
        edit_mode=False
    )


# CREATE EDUCATION

@app.route("/dashboard/education/add", methods=["POST"])
@login_required
def add_education():

    data = get_portfolio()

    institution = request.form.get("institution", "").strip()
    degree = request.form.get("degree", "").strip()
    period = request.form.get("period", "").strip()

    if not institution or not degree or not period:
        flash("Semua data pendidikan wajib diisi.", "error")
        return redirect(url_for("manage_education"))

    data["education"].append({
        "institution": institution,
        "degree": degree,
        "period": period
    })

    save_portfolio(data)

    flash("Data pendidikan berhasil ditambahkan!", "success")

    return redirect(url_for("manage_education"))


# UPDATE EDUCATION

@app.route(
    "/dashboard/education/edit/<int:education_index>",
    methods=["GET", "POST"]
)
@login_required
def edit_education(education_index):

    data = get_portfolio()
    education = data["education"]

    if education_index < 0 or education_index >= len(education):
        flash("Data pendidikan tidak ditemukan.", "error")
        return redirect(url_for("manage_education"))

    selected_education = education[education_index]

    if request.method == "POST":

        institution = request.form.get("institution", "").strip()
        degree = request.form.get("degree", "").strip()
        period = request.form.get("period", "").strip()

        if not institution or not degree or not period:
            flash("Semua data pendidikan wajib diisi.", "error")

            return redirect(
                url_for(
                    "edit_education",
                    education_index=education_index
                )
            )

        selected_education["institution"] = institution
        selected_education["degree"] = degree
        selected_education["period"] = period

        save_portfolio(data)

        flash("Data pendidikan berhasil diperbarui!", "success")

        return redirect(url_for("manage_education"))

    return render_template(
        "education.html",
        data=data,
        edit_mode=True,
        edit_education=selected_education,
        education_index=education_index
    )


# DELETE EDUCATION

@app.route(
    "/dashboard/education/delete/<int:education_index>",
    methods=["POST"]
)
@login_required
def delete_education(education_index):

    data = get_portfolio()
    education = data["education"]

    if education_index < 0 or education_index >= len(education):
        flash("Data pendidikan tidak ditemukan.", "error")
        return redirect(url_for("manage_education"))

    education.pop(education_index)

    save_portfolio(data)

    flash("Data pendidikan berhasil dihapus!", "success")

    return redirect(url_for("manage_education"))


# ==============================
# LOGOUT
# ==============================

@app.route("/logout")
@login_required
def logout():

    session.pop("admin", None)

    flash("Kamu berhasil logout.", "success")

    return redirect(url_for("login"))


# ==============================
# MENJALANKAN APLIKASI
# ==============================

if __name__ == "__main__":
    app.run(debug=True)
