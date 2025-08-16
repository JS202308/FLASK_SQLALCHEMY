from typing import Optional, List

from flask import Flask, render_template, redirect, request, url_for

from models import Session, User, Things, Subject, UserSubjAssoc, Base, engine

Base.metadata.create_all(bind=engine)

app = Flask(__name__)


@app.route("/add_things/", methods=["GET", "POST"])
def add_thing():
    if request.method == "POST":
        name = request.form.get("name")
        thing = Things(name=name)
        with Session() as session:
            session.add(thing)
            session.commit()

        return redirect(url_for("get_things"))
    
    return render_template("add_things.html")


@app.get("/things/")
def get_things():
    with Session() as session:
        thing = session.query(Things).all()
        return render_template("things.html", things=thing)
    

@app.get("/")
def index():
    return redirect(url_for("get_things"))



@app.get("/del-things/<int:id>/")
def remove_thing(id: int):
    with Session() as session:
        things = session.query(Things).filter_by(id=id).first()
        session.delete(things)
        session.commit ()
        return redirect(url_for("get_things"))
    

if __name__ == ("__main__"):
    app.run(debug=True)


