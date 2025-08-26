from flask import Flask, render_template, redirect

from data import db_session
from data.users import User
from data.jobs import Jobs
from forms.user import RegisterForm


def main():

    db_session.global_init("db/mars_explorer.db")

    session = db_session.create_session()

    user = User()
    user.surname = "Scott"
    user.name = "Ridley"
    user.age = 21
    user.position = "captain"
    user.speciality = "research engineer"
    user.address = "module_1"
    user.email = "scott_chief@mars.org"
    user.hashed_password = "cap"

    session.add(user)
    session.commit()

    job = Jobs()
    job.team_leader = 1
    job.job = 'deployment of residential modules 1 and 2'
    job.work_size = 15
    job.collaborators = '2, 3'
    job.is_finished = False

    session.add(job)
    session.commit()

    user = User()
    user.surname = "Sovenish"
    user.name = "James"
    user.age = 35
    user.position = "navigator"
    user.speciality = "universe researcher"
    user.address = "module_2"
    user.email = "james_navi@mars.org"
    user.hashed_password = "nav"

    session.add(user)
    session.commit()

    user = User()
    user.surname = "Kazinski"
    user.name = "Rachel"
    user.age = 23
    user.position = "doctor"
    user.speciality = "nurse, surgeon, psychologist"
    user.address = "module_3"
    user.email = "rache_healer@mars.org"
    user.hashed_password = "doc"

    session.add(user)
    session.commit()

    user = User()
    user.surname = "Gishzen"
    user.name = "Red"
    user.age = 28
    user.position = "mechanic"
    user.speciality = "hand engineer"
    user.address = "module_4"
    user.email = "red_crafty@mars.org"
    user.hashed_password = "mech"

    session.add(user)
    session.commit()


if __name__ == '__main__':
    main()