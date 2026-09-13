# -*- coding: utf-8 -*-
# pylint: disable=too-few-public-methods
"""
Crossword hints database model
We ignire the pylint warning about too few public methods because
these are database models and don't need to have any public methods.
"""

from datetime import datetime
from peewee import (
    AutoField,
    CharField,
    DateTimeField,
    IntegerField,
    TextField,
    ForeignKeyField,
    Model,
)
from crossword_hints import database

__all__ = ["database", "init_db"]

"""
Initialise the database - only to be used for testing and database restore
To bootstrap a database, either empty or with new schema:
Params:
  None
Returns:
  None
"""


def init_db():
    """
    Database initialiser
    """
    database.create_tables(
        [
            SetterTypes,
            CrosswordSetters,
            SolutionTypes,
            CrosswordSolutions,
            ActivityLogs,
            CueWords,
            Users,
        ]
    )


class BaseModel(Model):
    """
    D  A  T  A  B  A  S  E     M  O  D  E  L  L  I  N  G

    """

    class Meta:
        """
        A base model that will use our Sqlite database.
        Appears to be incompatible with Flask TestCase
        """
        database = database
        legacy_table_names = False
        def __str__(self):
            return f"{self.__class__.__name__}"
        def __init__(self, db, ltn=False):
            super().__init__(db)
            self.legacy_table_names = ltn


class ActivityLogs(BaseModel):
    """
    Activity log model
    """
    class Meta:
        """
        Activity log model meta class
        """
        table_name = "activity_logs"
    rowid = AutoField()
    actor = CharField(max_length=32)
    action = CharField(max_length=32)
    item_type = CharField(max_length=32)
    item_id = IntegerField()
    act_action = TextField()
    created_at = CharField(max_length=32)
    updated_at = DateTimeField(default=datetime.now())


class SetterTypes(BaseModel):
    """
    Setter types model
    """
    class Meta:
        """
        Setter types model meta class
        """
        table_name = "setter_types"
    rowid = AutoField()
    name = CharField(null=False, max_length=16, unique=True)
    description = TextField()
    created_at = DateTimeField(default=datetime.now())
    updated_at = DateTimeField(default=datetime.now())


class CrosswordSetters(BaseModel):
    """
    Crossword setters model
    """
    class Meta:
        """
        Crossword setters model meta class
        """
        table_name = "crossword_setters"
    rowid = AutoField()
    name = CharField(null=False, unique=True, max_length=32)
    setter_type = ForeignKeyField(SetterTypes)
    description = TextField()
    created_at = DateTimeField(default=datetime.now())
    updated_at = DateTimeField(default=datetime.now())


class SolutionTypes(BaseModel):
    """
    Solution types model
    """

    class Meta:
        """
        Solution types model meta class
        """
        table_name = "solution_types"

    rowid = AutoField()
    name = CharField(null=False, unique=True, max_length=32)
    description = TextField()
    created_at = DateTimeField(default=datetime.now())
    updated_at = DateTimeField(default=datetime.now())


class CrosswordSolutions(BaseModel):
    """
    Crossword solutions model
    """

    class Meta:
        """
        Crossword solutions model meta class
        """
        table_name = "crossword_solutions"

    rowid = AutoField()
    crossword_setter = ForeignKeyField(CrosswordSetters)
    clue = CharField(null=False, max_length=96)
    solution = CharField(null=False, max_length=128)
    solution_hint = CharField(null=False, max_length=128)
    solution_type = ForeignKeyField(SolutionTypes)
    created_at = DateTimeField(default=datetime.now())
    updated_at = DateTimeField(default=datetime.now())


class CueWords(BaseModel):
    """
    Cue words model
    """
    class Meta:
        """
        Cue words model meta class
        """
        table_name = "cue_words"
    rowid = AutoField()
    cue_word = CharField(null=False, max_length=32)
    meaning = CharField(null=False, max_length=128)
    created_at = DateTimeField(default=datetime.now())
    updated_at = DateTimeField(default=datetime.now())


class Users(BaseModel):
    """
    Users model
    """
    class Meta:
        """
        Users model meta class
        """
        table_name = "users"
    rowid = AutoField()
    username = CharField(null=False, max_length=32, unique=True)
    created_at = DateTimeField(default=datetime.now())
    updated_at = DateTimeField(default=datetime.now())
