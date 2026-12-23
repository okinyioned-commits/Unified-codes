# UUTUAS Initial Global Research Baseline

**Version:** 0.1.0  
**Status:** Preliminary source-led design evidence; not a global census.

## 1. Purpose

This baseline records early authoritative and research sources that inform the design of UUTUAS. It is a starting point for structured institution-by-institution research. It does not claim that every university or every timetable has been studied.

## 2. Initial source observations

| Jurisdiction / institution | Source type | Observed design feature | UUTUAS implication |
|---|---|---|---|
| Kenya — Commission for University Education | Regulator curriculum guidance | Programme documentation includes unit codes/titles, credit/contact hours, lecturer and student workload, and unit distribution by academic period | Store curriculum structure and workload as linked but separate records |
| Kenya — CUE Universities Standards and Guidelines (2014) | Regulator guidance | Semester, trimester and quarter structures are recognized; instructional and notional workload distinctions are specified | Calendar and credit rules must be jurisdiction-versioned |
| United Arab Emirates — UAE University | Official university procedure | Class schedules can include course/section identifiers, credits, weekly meeting pattern, room, instructor and final-exam schedule | Timetable events need section, time, venue, instructor and examination links |
| Hong Kong — HKU programme schedule example | Official university programme page | Three teaching periods, evening/weekend classes and intensive teaching are described; contact hours and study calendar vary | Support block/intensive, evening/weekend and part-time delivery |
| United States — Purdue University | Official registrar guidance | Schedule-type classifications describe instructional format, activity, instructor relationship and setting | Use configurable event/activity types, not just lecture slots |
| Poland — AGH University case in ITC 2019 research | Peer-reviewed scheduling research | Faculty-level timetabling, shared resources, curriculum reservations and student sectioning are discussed | Model cross-faculty resources and section assignment |
| International research — university coursework timetabling | Peer-reviewed research, 2023 | Multi-objective optimization considers curriculum compliance, student workload and instructor workload | Separate hard feasibility constraints from quality objectives |
| International research — curriculum-based timetabling | Peer-reviewed research, 2024/2025 | Individual study paths, parallel sections and uncertainty in student demand are addressed | Support flexible student pathways and forecast uncertainty |

## 3. Initial source register

1. Commission for University Education (Kenya), *Guidelines for Designing Curriculum for University Academic Programme* (March 2009).  
   https://www.cue.or.ke/index.php?Itemid=267&download=88%3Aguidelines-for-designing-curriculum-for-university-academic-programme&id=16%3Astandards-and-guidelines&option=com_phocadownload&view=category

2. Commission for University Education (Kenya), *Universities Standards and Guidelines* (2014).  
   https://www.cue.or.ke/index.php?Itemid=329&download=101%3Auniversities-standards-and-guidelines-2014&id=16%3Astandards-and-guidelines&option=com_phocadownload&view=category

3. United Arab Emirates University, *Admissions and Enrollment Procedures*, section on scheduling.  
   https://www.uaeu.ac.ae/en/about/procedures/admissions_and_enrollment/pro-ae_03_en.pdf

4. HKU School of Professional and Continuing Education / programme schedule example, *Class Schedule*.  
   https://www.ecom-icom.hku.hk/Curriculum/Schedule

5. Purdue University Registrar, *Schedule Type Classifications*.  
   https://purdue.edu/registrar/faculty-staff/curriculum/schedule-type-classifications/

6. Steiner, E., Pferschy, U. & Schaerf, A. (2024/2025), *Curriculum-based university course timetabling considering individual course of studies*, Journal of Scheduling.  
   https://link.springer.com/article/10.1007/s10100-024-00923-2

7. Mallari, C.B., San Juan, J.L. & Li, R. (2023), *The university coursework timetabling problem: An optimization approach to synchronizing course calendars*, Computers & Industrial Engineering.  
   https://www.sciencedirect.com/science/article/pii/S0360835223005855

8. Müller, T., Murray, K. & Schluttenhofer, S., *University Course Timetabling & Student Sectioning System*.  
   https://www.unitime.org/papers/icaps07.pdf

9. *Real-world university course timetabling at the International Timetabling Competition 2019*, Journal of Scheduling.  
   https://link.springer.com/article/10.1007/s10951-023-00801-w

## 4. Preliminary conclusions

- Academic calendars are not globally uniform. The data model must support semesters, trimesters, quarters, modular and intensive/block delivery.
- A course catalogue is not a timetable. Unit identity, programme placement, class offering and scheduled event must be separate linked records.
- Credits cannot be compared by number alone. Jurisdiction, qualification framework, notional hours and teaching format must be recorded.
- A timetable must be checked against student/cohort, instructor, room, campus, modality and curriculum constraints.
- Official data may be incomplete or restricted. UUTUAS must publish coverage and missingness rather than filling gaps with assumptions.
- Optimization must expose trade-offs and infeasibility; it must not conceal violations of institutional rules.

## 5. Research limitations

This is a small initial source sample, not representative of all regions or institution types. Some sources are policy examples or research case studies rather than complete current university timetable datasets. Each source must be rechecked for current validity before operational use. The next research stage should add official institutions across Africa, Europe, Asia-Pacific, North America, Latin America and the Middle East, with source dates and coverage status.

## 6. Next evidence tasks

- Build a jurisdiction register with regulator and qualification-framework sources.
- Build an institution register using official recognized-university lists.
- Capture official academic calendar and timetable links for each pilot institution.
- Record the year and scope of each timetable; distinguish sample, draft, archived and current.
- Add unit catalogues and programme structures only where official evidence is available.
- Obtain independent review of the comparability rules before publishing cross-country rankings or equivalency claims.
