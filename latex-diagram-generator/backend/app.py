from flask import Flask, request, jsonify, send_file
from tikz_generator import generate_latex
from nlp_parser import parse_description
import subprocess
import os

app = Flask(__name__)

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    description = data.get("description")

    if not description:
        return jsonify({"error": "No description provided"}), 400

    tikz_code = parse_description(description)
    latex_code = generate_latex(tikz_code)

    with open("output.tex", "w") as f:
        f.write(latex_code)

    subprocess.run(["pdflatex", "output.tex"], stdout=subprocess.DEVNULL)

    return jsonify({
        "message": "TikZ code generated successfully",
        "tikz_code": tikz_code
    })

@app.route("/download", methods=["GET"])
def download_pdf():
    return send_file("output.pdf", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)