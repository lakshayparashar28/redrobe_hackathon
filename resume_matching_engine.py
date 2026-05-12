import re
import math

SKILL_ALIASES = {
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",
    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",
    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",
    "pandas": "pandas",
    "numpy": "numpy",
    "react": "react",
    "reacts": "react",
    "reactjs": "react",
    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",
    "redux": "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",
    "jest": "jest",
    "graphql": "graphql",
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot",
    "springboot": "spring_boot",
    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",
    "microservices": "microservices",
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    "android": "android",
    "firebase": "firebase",
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}



resumes = [
    {"id": "01", "name": "Arjun Sharma", "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": "02", "name": "Priya Nair", "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": "03", "name": "Rahul Gupta", "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": "04", "name": "Sneha Patel", "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": "05", "name": "Vikram Singh", "skills": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": "06", "name": "Ananya Krishnan", "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": "07", "name": "Karan Mehta", "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": "08", "name": "Deepika Rao", "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": "09", "name": "Aditya Kumar", "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": "10", "name": "Meera Iyer", "skills": "python, R, statistics, ML, regression, clustering, Power-BI"},
]


job_descriptions = [
    {
        "id": "JD-1",
        "company": "Kakao",
        "role": "ML Engineer",
        "requiredskills": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "PyTorch",
            "SQL",
            "Data Visualization"
        ],
        "preferredskills": [
            "NLP",
            "BERT",
            "Feature Engineering",
            "Statistics"
        ]
    },

    {
        "id": "JD-2",
        "company": "Naver",
        "role": "Backend Engineer",
        "requiredskills": [
            "Java",
            "Spring Boot",
            "MySQL",
            "PostgreSQL",
            "Microservices",
            "Docker",
            "Kubernetes"
        ],
        "preferredskills": [
            "REST API",
            "CI/CD",
            "Redis"
        ]
    },

    {
        "id": "JD-3",
        "company": "Line",
        "role": "Frontend Engineer",
        "requiredskills": [
            "JavaScript",
            "React",
            "Vue",
            "TypeScript",
            "REST API",
            "HTML/CSS"
        ],
        "preferredskills": [
            "Node.js",
            "GraphQL",
            "Redux",
            "Jest",
            "AWS"
        ]
    },
]



def normalize_skills(skills):

    skills = skills.lower()

    skills = re.sub(r'[^\w\s,]', '', skills)

    skills = skills.split(',')

    skills = [skill.strip() for skill in skills]

    skills = [SKILL_ALIASES.get(skill, skill) for skill in skills]

    skills = [skill for skill in skills if skill in SKILL_ALIASES.values()]

    return skills



def deduplicate_skills(skills):
    return list(set(skills))


def build_vocabulary(resumes):

    vocabulary = []

    for resume in resumes:

        skills = normalize_skills(resume['skills'])

        skills = deduplicate_skills(skills)

        vocabulary.extend(skills)

    vocabulary = list(set(vocabulary))

    vocabulary.sort()

    return vocabulary


def computetfidf(resumes, vocabulary):

    tf_idf = []

    total_resumes = len(resumes)

    for resume in resumes:

        skills = normalize_skills(resume['skills'])

        skills = deduplicate_skills(skills)

        tf = {}

        for skill in skills:
            tf[skill] = 1 / len(skills)

        idf = {}

        for skill in vocabulary:

            document_count = sum(
                1 for r in resumes
                if skill in normalize_skills(r['skills'])
            )

            if document_count == 0:
                idf[skill] = 0
            else:
                idf[skill] = math.log(total_resumes / document_count)

        vector = {}

        for skill in vocabulary:
            vector[skill] = tf.get(skill, 0) * idf[skill]

        tf_idf.append(vector)

    return tf_idf


def buildjobdescriptionvectors(jobdescriptions, vocabulary):

    jobdescriptionvectors = []

    for jobdescription in jobdescriptions:

        requiredskills = [
            SKILL_ALIASES.get(skill.lower(), skill.lower())
            for skill in jobdescription['requiredskills']
        ]

        preferredskills = [
            SKILL_ALIASES.get(skill.lower(), skill.lower())
            for skill in jobdescription['preferredskills']
        ]

        skills = requiredskills + preferredskills

        vector = [
            1 if skill in skills else 0
            for skill in vocabulary
        ]

        jobdescriptionvectors.append(vector)

    return jobdescriptionvectors



def computecosinesimilarity(tfidf, jobdescription_vectors, vocabulary):

    similarities = []

    for tfidfvector in tfidf:

        similarities.append([])

        for jobdescriptionvector in jobdescription_vectors:

            tfidflist = [
                tfidfvector.get(skill, 0)
                for skill in vocabulary
            ]

            dotproduct = sum(
                a * b
                for a, b in zip(tfidflist, jobdescriptionvector)
            )

            magnitudetfidf = math.sqrt(
                sum(a ** 2 for a in tfidflist)
            )

            magnitudejobdescription = math.sqrt(
                sum(a ** 2 for a in jobdescriptionvector)
            )

            if magnitudetfidf * magnitudejobdescription == 0:
                similarity = 0
            else:
                similarity = (
                    dotproduct /
                    (magnitudetfidf * magnitudejobdescription)
                )

            similarities[-1].append(similarity)

    return similarities



def rankresumes(similarities, resumes):

    print("\nRanking resumes...\n")

    ranked_resumes = []

    for i, resume in enumerate(resumes):

        similarity_score = max(similarities[i])

        ranked_resumes.append((resume, similarity_score))

    ranked_resumes.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return ranked_resumes



vocabulary = build_vocabulary(resumes)

tfidf = computetfidf(resumes, vocabulary)

job_vectors = buildjobdescriptionvectors(
    job_descriptions,
    vocabulary
)

similarities = computecosinesimilarity(
    tfidf,
    job_vectors,
    vocabulary
)

ranked_resumes = rankresumes(
    similarities,
    resumes
)


print("=" * 60)
print("FINAL RANKED RESUMES")
print("=" * 60)

for rank, (resume, score) in enumerate(ranked_resumes, start=1):

    print(f"\nRank #{rank}")

    print(f"Name   : {resume['name']}")

    print(f"ID     : {resume['id']}")

    print(f"Skills : {resume['skills']}")

    print(f"Score  : {score:.4f}")

print("\nCompleted Successfully!")