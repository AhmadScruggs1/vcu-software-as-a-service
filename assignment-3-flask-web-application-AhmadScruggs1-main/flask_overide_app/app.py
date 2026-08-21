from flask import Flask, render_template, request, redirect, url_for, flash
from flask_bootstrap import Bootstrap
from flask_moment import Moment
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ahmadsecretkey'

bootstrap = Bootstrap(app)
moment = Moment(app)

# Flask-ETF form
class OverrideForm(FlaskForm):
    student_name = StringField("Student Name", validators=[DataRequired()])
    student_id = StringField("Student ID", validators=[DataRequired()])
    course_name = StringField("Course Name", validators=[DataRequired()])
    course_number = StringField("Course Number", validators=[DataRequired()])
    justification = StringField("Justification (Optional)")
    submit = SubmitField("Submit")

# Home route, displays the form
@app.route('/', methods = ['GET', 'POST'])
def override_form():
    form = OverrideForm()

    if form.validate_on_submit(): 
       return redirect(url_for('success'))

    return render_template('form.html', form=form)

# Success route
@app.route('/success')
def success():
    return render_template('success.html')

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run()