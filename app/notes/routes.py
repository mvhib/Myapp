from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from .. import db
from ..models import Note
from ..forms import NoteForm

notes = Blueprint('notes', __name__)

@notes.route('/')
@login_required
def home():
    form = NoteForm()
    user_notes = Note.query.filter_by(user_id=current_user.id).all()
    return render_template('index.html', notes=user_notes, form=form)

@notes.route('/add-note', methods=['POST'])
@login_required
def add_note():
    form = NoteForm()
    if form.validate_on_submit():
        new_note = Note(
            title=form.title.data,
            content=form.content.data,
            user_id=current_user.id
        )
        db.session.add(new_note)
        db.session.commit()
    return redirect(url_for('notes.home'))

@notes.route('/delete-note/<int:id>')
@login_required
def delete_note(id):
    note = Note.query.get_or_404(id)
    db.session.delete(note)
    db.session.commit()
    return redirect(url_for('notes.home'))