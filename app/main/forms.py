from flask_wtf import FlaskForm
from wtforms import SubmitField

class DummyForm(FlaskForm):
    submit = SubmitField("Click")
