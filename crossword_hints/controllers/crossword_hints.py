# -*- coding: utf-8 -*-
"""
C  R  O  S  S  W  O  R  D      H  I  N  T  S
"""

from flask import request, flash, render_template
from peewee import JOIN, fn
from crossword_hints.models.crossword_hints import (
    CrosswordSetters,
    SolutionTypes,
    CrosswordSolutions,
)
from crossword_hints import application
from crossword_hints.views.crossword_hints import sanitize_input


@application.route("/crossword-hints/heartbeat", methods=["GET"])
def heartbeat():
    """
    Healthcheck
    """
    return "OK"


@application.route("/crossword-hints/", methods=["GET", "POST"])
@application.route("/", methods=["GET", "POST"])
def crossword_hints_index():
    """
    Crossword hints index
    """
    if request.method == "GET":
        return render_template("crossword-hints/index.html", r=request)
    rc, fdata = sanitize_input(request.form)
    if not rc == "":
        flash(rc)
        return render_template(
            "crossword-hints/index.html", r=request, sbmt=request.form["submit"]
        )

    clueset = (
        CrosswordSetters.select(
            CrosswordSolutions.rowid.alias("csid"),
            CrosswordSolutions.solution,
            CrosswordSolutions.clue,
            CrosswordSolutions.solution_hint.alias("hint"),
            SolutionTypes.name.alias("soltype"),
            SolutionTypes.description.alias("soltypedesc"),
            CrosswordSetters.name.alias("setter"),
        )
        .join(
            CrosswordSolutions,
            JOIN.INNER,
            on=(CrosswordSetters.rowid == CrosswordSolutions.crossword_setter),
        )
        .join(
            SolutionTypes,
            JOIN.INNER,
            on=(CrosswordSolutions.solution_type == SolutionTypes.rowid),
        )
        .where(CrosswordSolutions.clue.contains(format(fdata["cue_word"])))
        .order_by(fn.Lower(CrosswordSolutions.solution))
        .dicts()
    )
    return render_template(
        "crossword-hints/index.html",
        r=request,
        clues=clueset,
        cue_word=format(fdata["cue_word"]),
    )
