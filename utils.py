# utils.py 
import random


colours = {
    "background": "lightgray",
    "foreground": "white",
    "course_container": "gray",
    "course_text": "white",
    "label_container": "gray"
}

cmpt_courses = {
    "CMPT 102": "Introduction to Scientific Computer Programming",
    "CMPT 105W": "Social Issues and Communication Strategies in Computing Science",
    "CMPT 106": "Applied Science, Technology and Society",
    "CMPT 110": "Programming in Visual Basic",
    "CMPT 115": "Exploring Computer Science",
    "CMPT 118": "Special Topics in Computer and Information Technology",
    "CMPT 120": "Introduction to Computing Science and Programming I",
    "CMPT 125": "Introduction to Computing Science and Programming II",
    "CMPT 128": "Introduction to Computing Science and Programming for Engineers",
    "CMPT 129": "Introduction to Computing Science and Programming for Mathematics and Statistics",
    "CMPT 130": "Introduction to Computer Programming I",
    "CMPT 135": "Introduction to Computer Programming II",
    "CMPT 166": "An Animated Introduction to Programming",
    "CMPT 201": "Systems Programming",
    "CMPT 210": "Probability and Computing",
    "CMPT 213": "Object Oriented Design in Java",
    "CMPT 218": "Special Topics in Computing Science",
    "CMPT 225": "Data Structures and Programming",
    "CMPT 263": "Introduction to Human-Centered Computing",
    "CMPT 272": "Web I - Client-side Development",
    "CMPT 275": "Software Engineering I",
    "CMPT 276": "Introduction to Software Engineering",
    "CMPT 295": "Introduction to Computer Systems",
    "CMPT 300": "Operating Systems I",
    "CMPT 303": "Operating Systems",
    "CMPT 305": "Computer Simulation and Modelling",
    "CMPT 307": "Data Structures and Algorithms",
    "CMPT 308": "Computability and Complexity",
    "CMPT 310": "Introduction to Artificial Intelligence",
    "CMPT 318": "Special Topics in Computing Science",
    "CMPT 320": "Social Implications - Computerized Society",
    "CMPT 340": "Biomedical Computing",
    "CMPT 353": "Computational Data Science",
    "CMPT 354": "Database Systems I",
    "CMPT 361": "Introduction to Visual Computing",
    "CMPT 362": "Mobile Applications Programming and Design",
    "CMPT 363": "User Interface Design",
    "CMPT 365": "Multimedia Systems",
    "CMPT 371": "Data Communications and Networking",
    "CMPT 372": "Web II - Server-side Development",
    "CMPT 373": "Software Development Methods",
    "CMPT 376W": "Professional Responsibility and Technical Writing",
    "CMPT 379": "Principles of Compiler Design",
    "CMPT 383": "Comparative Programming Languages",
    "CMPT 384": "Symbolic Computing",
    "CMPT 400": "3D Computer Vision",
    "CMPT 403": "System Security and Privacy",
    "CMPT 404": "Cryptography and Cryptographic Protocols",
    "CMPT 405": "Design and Analysis of Computing Algorithms",
    "CMPT 406": "Computational Geometry",
    "CMPT 407": "Computational Complexity",
    "CMPT 409": "Special Topics in Theoretical Computing Science",
    "CMPT 410": "Machine Learning",
    "CMPT 411": "Knowledge Representation",
    "CMPT 412": "Computer Vision",
    "CMPT 413": "Computational Linguistics",
    "CMPT 415": "Special Research Projects",
    "CMPT 416": "Special Research Projects",
    "CMPT 417": "Intelligent Systems",
    "CMPT 419": "Special Topics in Artificial Intelligence",
    "CMPT 420": "Deep Learning",
    "CMPT 426": "Practicum I",
    "CMPT 427": "Practicum II",
    "CMPT 428": "Practicum III",
    "CMPT 429": "Practicum IV",
    "CMPT 430": "Practicum V",
    "CMPT 431": "Distributed Systems",
    "CMPT 433": "Embedded Systems",
    "CMPT 441": "Computational Biology",
    "CMPT 450": "Computer Architecture",
    "CMPT 454": "Database Systems II",
    "CMPT 456": "Information Retrieval and Web Search",
    "CMPT 459": "Special Topics in Database Systems",
    "CMPT 461": "Computational Photography and Image Manipulation",
    "CMPT 464": "Geometric Modelling in Computer Graphics",
    "CMPT 466": "Animation",
    "CMPT 467": "Visualization",
    "CMPT 469": "Special Topics in Computer Graphics",
    "CMPT 471": "Networking II",
    "CMPT 473": "Software Testing, Reliability and Security",
    "CMPT 474": "Web Systems Architecture",
    "CMPT 475": "Requirements Engineering",
    "CMPT 476": "Introduction to Quantum Algorithms",
    "CMPT 477": "Introduction to Formal Verification",
    "CMPT 478": "Current Topics in Quantum Computing",
    "CMPT 479": "Special Topics in Computing Systems",
    "CMPT 489": "Special Topics in Programming Languages",
    "CMPT 493": "Digital Media Practicum",
    "CMPT 494": "Software Systems Program Capstone Project I",
    "CMPT 495": "Software Systems Capstone Project II",
    "CMPT 496": "Directed Studies",
    "CMPT 497": "Dual Degree Program Capstone Project",
    "CMPT 498": "Honours Research Project",
    "CMPT 499": "Special Topics in Computer Hardware"
}

cmpt_courses_new = {
    "CMPT 102": {
        "name": "Introduction to Scientific Computer Programming",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 105W": {
        "name": "Social Issues and Communication Strategies in Computing Science",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 106": {
        "name": "Applied Science, Technology and Society",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 110": {
        "name": "Programming in Visual Basic",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 115": {
        "name": "Exploring Computer Science",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 118": {
        "name": "Special Topics in Computer and Information Technology",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 120": {
        "name": "Introduction to Computing Science and Programming I",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 125": {
        "name": "Introduction to Computing Science and Programming II",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 128": {
        "name": "Introduction to Computing Science and Programming for Engineers",
        "points": 0,
        "available_seats": 1
    },
    "CMPT 129": {
        "name": "Introduction to Computing Science and Programming for Mathematics and Statistics",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 130": {
        "name": "Introduction to Computer Programming I",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 135": {
        "name": "Introduction to Computer Programming II",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 166": {
        "name": "An Animated Introduction to Programming",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 201": {
        "name": "Systems Programming",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 210": {
        "name": "Probability and Computing",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 213": {
        "name": "Object Oriented Design in Java",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 218": {
        "name": "Special Topics in Computing Science",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 225": {
        "name": "Data Structures and Programming",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 263": {
        "name": "Introduction to Human-Centered Computing",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 272": {
        "name": "Web I - Client-side Development",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 275": {
        "name": "Software Engineering I",
        "points": 0,
        "available_seats": 1
    },
    "CMPT 276": {
        "name": "Introduction to Software Engineering",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 295": {
        "name": "Introduction to Computer Systems",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 300": {
        "name": "Operating Systems I",
        "points": 0,
        "available_seats": 1
    },
    "CMPT 303": {
        "name": "Operating Systems",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 305": {
        "name": "Computer Simulation and Modelling",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 307": {
        "name": "Data Structures and Algorithms",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 308": {
        "name": "Computability and Complexity",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 310": {
        "name": "Introduction to Artificial Intelligence",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 318": {
        "name": "Special Topics in Computing Science",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 320": {
        "name": "Social Implications - Computerized Society",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 340": {
        "name": "Biomedical Computing",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 353": {
        "name": "Computational Data Science",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 354": {
        "name": "Database Systems I",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 361": {
        "name": "Introduction to Visual Computing",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 362": {
        "name": "Mobile Applications Programming and Design",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 363": {
        "name": "User Interface Design",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 365": {
        "name": "Multimedia Systems",
        "points":2,
        "available_seats": 1
    },
    "CMPT 371": {
        "name": "Data Communications and Networking",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 372": {
        "name": "Web II - Server-side Development",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 373": {
        "name": "Software Development Methods",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 376W": {
        "name": "Professional Responsibility and Technical Writing",
        "points": 4,
        "available_seats": 1
    },
    "CMPT 379": {
        "name": "Principles of Compiler Design",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 383": {
        "name": "Comparative Programming Languages",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 384": {
        "name": "Symbolic Computing",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 400": {
        "name": "3D Computer Vision",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 403": {
        "name": "System Security and Privacy",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 404": {
        "name": "Cryptography and Cryptographic Protocols",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 405": {
        "name": "Design and Analysis of Computing Algorithms",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 406": {
        "name": "Computational Geometry",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 407": {
        "name": "Computational Complexity",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 409": {
        "name": "Special Topics in Theoretical Computing Science",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 410": {
        "name": "Machine Learning",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 411": {
        "name": "Knowledge Representation",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 412": {
        "name": "Computer Vision",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 413": {
        "name": "Computational Linguistics",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 415": {
        "name": "Special Research Projects",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 416": {
        "name": "Special Research Projects",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 417": {
        "name": "Intelligent Systems",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 419": {
        "name": "Special Topics in Artificial Intelligence",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 420": {
        "name": "Deep Learning",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 426": {
        "name": "Practicum I",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 427": {
        "name": "Practicum II",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 428": {
        "name": "Practicum III",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 429": {
        "name": "Practicum IV",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 430": {
        "name": "Practicum V",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 431": {
        "name": "Distributed Systems",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 433": {
        "name": "Embedded Systems",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 441": {
        "name": "Computational Biology",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 450": {
        "name": "Computer Architecture",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 454": {
        "name": "Database Systems II",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 456": {
        "name": "Information Retrieval and Web Search",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 459": {
        "name": "Special Topics in Database Systems",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 461": {
        "name": "Computational Photography and Image Manipulation",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 464": {
        "name": "Geometric Modelling in Computer Graphics",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 466": {
        "name": "Animation",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 467": {
        "name": "Visualization",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 469": {
        "name": "Special Topics in Computer Graphics",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 471": {
        "name": "Networking II",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 473": {
        "name": "Software Testing, Reliability and Security",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 474": {
        "name": "Web Systems Architecture",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 475": {
        "name": "Requirements Engineering",
        "points": 3,
        "available_seats": 1
    },
    "CMPT 476": {
        "name": "Introduction to Quantum Algorithms",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 477": {
        "name": "Introduction to Formal Verification",
        "points": 2,
        "available_seats": 1
    },
    "CMPT 478": {
        "name": "Current Topics in Quantum Computing",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 479": {
        "name": "Special Topics in Computing Systems",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 489": {
        "name": "Special Topics in Programming Languages",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 493": {
        "name": "Digital Media Practicum",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 494": {
        "name": "Software Systems Program Capstone Project I",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 495": {
        "name": "Software Systems Capstone Project II",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 496": {
        "name": "Directed Studies",
        "points": 0,
        "available_seats": 1
    },
    "CMPT 497": {
        "name": "Dual Degree Program Capstone Project",
        "points": 0,
        "available_seats": 1
    },
    "CMPT 498": {
        "name": "Honours Research Project",
        "points": 1,
        "available_seats": 1
    },
    "CMPT 499": {
        "name": "Special Topics in Computer Hardware",
        "points": 1,
        "available_seats": 1
    }
}

# for testing, created using courses_subset(courses) function
available_courses = {
    'CMPT 105W': 'Social Issues and Communication Strategies in Computing Science',
    'CMPT 106': 'Applied Science, Technology and Society',
    'CMPT 110': 'Programming in Visual Basic',
    'CMPT 115': 'Exploring Computer Science',
    'CMPT 118': 'Special Topics in Computer and Information Technology',
    'CMPT 120': 'Introduction to Computing Science and Programming I',
    'CMPT 125': 'Introduction to Computing Science and Programming II',
    'CMPT 128': 'Introduction to Computing Science and Programming for Engineers',
    'CMPT 166': 'An Animated Introduction to Programming',
    'CMPT 218': 'Special Topics in Computing Science',
    'CMPT 225': 'Data Structures and Programming',
    'CMPT 272': 'Web I - Client-side Development',
    'CMPT 295': 'Introduction to Computer Systems',
    'CMPT 305': 'Computer Simulation and Modelling',
    'CMPT 307': 'Data Structures and Algorithms',
    'CMPT 308': 'Computability and Complexity',
    'CMPT 310': 'Introduction to Artificial Intelligence',
    'CMPT 340': 'Biomedical Computing',
    'CMPT 354': 'Database Systems I',
    'CMPT 362': 'Mobile Applications Programming and Design',
    'CMPT 372': 'Web II - Server-side Development',
    'CMPT 373': 'Software Development Methods',
    'CMPT 379': 'Principles of Compiler Design',
    'CMPT 403': 'System Security and Privacy',
    'CMPT 404': 'Cryptography and Cryptographic Protocols',
    'CMPT 405': 'Design and Analysis of Computing Algorithms',
    'CMPT 406': 'Computational Geometry',
    'CMPT 407': 'Computational Complexity',
    'CMPT 409': 'Special Topics in Theoretical Computing Science',
    'CMPT 410': 'Machine Learning',
    'CMPT 411': 'Knowledge Representation',
    'CMPT 412': 'Computer Vision',
    'CMPT 413': 'Computational Linguistics',
    'CMPT 415': 'Special Research Projects',
    'CMPT 417': 'Intelligent Systems',
    'CMPT 426': 'Practicum I',
    'CMPT 429': 'Practicum IV',
    'CMPT 430': 'Practicum V',
    'CMPT 431': 'Distributed Systems',
    'CMPT 441': 'Computational Biology',
    'CMPT 450': 'Computer Architecture',
    'CMPT 459': 'Special Topics in Database Systems',
    'CMPT 464': 'Geometric Modelling in Computer Graphics',
    'CMPT 467': 'Visualization',
    'CMPT 473': 'Software Testing, Reliability and Security',
    'CMPT 475': 'Requirements Engineering',
    'CMPT 497': 'Dual Degree Program Capstone Project'
}

for info in cmpt_courses_new.values():
    info["available_seats"] = 3

def courses_subset(courses):
    """For testing, to create a random subset of half of the courses"""
    course_items = list(courses.items())
    random_indices = sorted(random.sample(range(len(course_items)), len(course_items) // 2))
    random_courses = dict(course_items[i] for i in random_indices)
    return random_courses
