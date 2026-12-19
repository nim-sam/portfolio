"""Academic and professional history."""

from portfolio.data.models import Education, Job

EDUCATION = [
    Education(
        id="educ1",
        image="/mcgill_logo.jpeg",
        program="Bachelor of Engineering (BEng.) in Computer Engineering",
        school="McGill University",
        date="2024 - 2028 (Expected)",
        points=[
            "Relevant Courses : Data Structures & Algorithms, Softwares and Systems (Bash, Linux, C), Computer Organization (CPU anatomy, Memory Hierarchy)",
        ],
    ),
]

JOBS = [
    Job(
        id="prof1",
        image="/matrox_logo.jpg",
        title="Applications Engineering Intern",
        company="Matrox Video Inc.",
        date="May 2025 - Aug. 2025",
        points=[
            "Designed and deployed a C#/.NET automation tool to parse and analyze product diagnostic logs from REST APIs, streamlining troubleshooting workflows for technical support engineers.",
            "Engineered two production-ready Lua applications for touch-panel integration; both were selected for the official customer SDK, improving deployment and client usability.",
            "Analyzed RTP/RTSP network traffic with Wireshark to debug customer reported issues for various product lines, resolving 10+ high-priority software tickets",
        ],
    ),
    Job(
        id="prof2",
        image="/csm_logo.png",
        title="Scientific Educator",
        company="Centre des sciences de Montréal",
        date="Jun. 2024 - Aug. 2024",
        points=[
            "Guided and assisted visitors through exhibitions and activities, answering questions, providing accurate information, and ensuring a welcoming and supportive experience.",
            "Facilitated hands-on activities and workshops for diverse audiences, including individuals, families, and school groups, by supporting tinkering projects and leading interactive science demonstrations.",
            "Prepared and delivered educational content by setting up experiments and demonstrations that made scientific concepts engaging and accessible to all audiences.",
        ],
    ),
    Job(
        id="prof3",
        image="/atwater_logo.jpg",
        title="Digital Literacy Facilitator",
        company="Atwater Library and Computer Center",
        date="Oct. 2022 - Jun. 2023",
        points=[
            "Led digital literacy workshops tailored to diverse groups, from beginners to advanced users, covering topics such as basic computer skills, online safety and productivity skills.",
            "Maintained instructional materials, including guides and handouts to support ongoing learning.",
            "Facilitated access to online educational resources, empowering participants with skills to enhance their personal and professional growth.",
        ],
    ),
]
