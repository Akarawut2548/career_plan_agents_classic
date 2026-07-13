#!/usr/bin/env python
import sys
import warnings

from career_plan_agents_classic.crew import CareerPlanAgentsClassic

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        "learner_profile": (
            "นักศึกษาวิทยาการคอมพิวเตอร์ที่มีทักษะพื้นฐานด้าน Python, HTML, "
            "JavaScript, และฐานข้อมูล สนใจอยากเป็น Software Developer, "
            "แต่ต้องปรับปรุงประสบการณ์การทำโปรเจกต์จริง, การทำงานเป็นทีม, "
            "Git/GitHub, และ system design."
        ),
        "target_career": "Software Developer",
        "self_assessment": (
            "Python 3/5, HTML 3/5, JavaScript 2/5, Database 2/5, "
            "Git/GitHub 1/5, Web Development 2/5, Software Engineering 2/5, "
            "System Design 1/5, Problem Solving 3/5, Teamwork 3/5, Communication 3/5."
        ),
        "required_qualifications": (
            "Programming in Python หรือ JavaScript, ความรู้ด้าน database, Git/GitHub, "
            "การพัฒนา web application, ความเข้าใจ SDLC, การแก้ปัญหา, "
            "basic system design, การทำงานเป็นทีม, การสื่อสาร, และทักษะการพัฒนา "
            "โปรเจกต์ในชีวิตจริง."
        ),
    }

    try:
        result = CareerPlanAgentsClassic().crew().kickoff(inputs=inputs)
        print(result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "learner_profile": "A Computer Science student",
        "target_career": "Software Developer",
        "self_assessment": "Python 3/5",
        "required_qualifications": "Programming in Python",
    }
    try:
        CareerPlanAgentsClassic().crew().train(
            n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        CareerPlanAgentsClassic().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "learner_profile": "A Computer Science student",
        "target_career": "Software Developer",
        "self_assessment": "Python 3/5",
        "required_qualifications": "Programming in Python",
    }
    try:
        CareerPlanAgentsClassic().crew().test(
            n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


if __name__ == "__main__":
    run()
