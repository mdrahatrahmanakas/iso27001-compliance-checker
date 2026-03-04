"""
ISO 27001:2022 Controls Data
Organized by Clause and Annex A Control Domains
"""

CLAUSES = {
    "4": {
        "title": "Context of the Organization",
        "controls": [
            {"id": "4.1", "title": "Understanding the organization and its context",
             "description": "Determine internal and external issues relevant to your purpose and ISMS."},
            {"id": "4.2", "title": "Understanding needs of interested parties",
             "description": "Identify interested parties and their requirements relevant to the ISMS."},
            {"id": "4.3", "title": "Determining the scope of the ISMS",
             "description": "Define the ISMS scope considering internal/external issues and interested party requirements."},
            {"id": "4.4", "title": "ISMS establishment and maintenance",
             "description": "Establish, implement, maintain, and continually improve the ISMS."},
        ]
    },
    "5": {
        "title": "Leadership",
        "controls": [
            {"id": "5.1", "title": "Leadership and commitment",
             "description": "Top management demonstrates leadership and commitment to the ISMS."},
            {"id": "5.2", "title": "Information security policy",
             "description": "Establish an information security policy appropriate to the organization."},
            {"id": "5.3", "title": "Organizational roles, responsibilities and authorities",
             "description": "Assign and communicate ISMS responsibilities and authorities."},
        ]
    },
    "6": {
        "title": "Planning",
        "controls": [
            {"id": "6.1.1", "title": "General risk planning",
             "description": "Consider risks and opportunities when planning for the ISMS."},
            {"id": "6.1.2", "title": "Information security risk assessment",
             "description": "Define and apply an information security risk assessment process."},
            {"id": "6.1.3", "title": "Information security risk treatment",
             "description": "Define and apply a risk treatment process; produce Statement of Applicability."},
            {"id": "6.2", "title": "Information security objectives",
             "description": "Establish measurable information security objectives at relevant functions/levels."},
            {"id": "6.3", "title": "Planning of changes",
             "description": "Carry out changes to the ISMS in a planned manner."},
        ]
    },
    "7": {
        "title": "Support",
        "controls": [
            {"id": "7.1", "title": "Resources",
             "description": "Determine and provide resources needed for ISMS establishment and maintenance."},
            {"id": "7.2", "title": "Competence",
             "description": "Ensure persons doing ISMS work are competent based on education, training, and experience."},
            {"id": "7.3", "title": "Awareness",
             "description": "Ensure persons are aware of the policy, their ISMS contribution, and non-conformance implications."},
            {"id": "7.4", "title": "Communication",
             "description": "Determine internal and external communication needs relevant to the ISMS."},
            {"id": "7.5", "title": "Documented information",
             "description": "Maintain documented information required by the ISMS and this standard."},
        ]
    },
    "8": {
        "title": "Operation",
        "controls": [
            {"id": "8.1", "title": "Operational planning and control",
             "description": "Plan, implement, control, and maintain processes to meet requirements."},
            {"id": "8.2", "title": "Information security risk assessment",
             "description": "Perform risk assessments at planned intervals or when significant changes occur."},
            {"id": "8.3", "title": "Information security risk treatment",
             "description": "Implement the risk treatment plan and retain documented information."},
        ]
    },
    "9": {
        "title": "Performance Evaluation",
        "controls": [
            {"id": "9.1", "title": "Monitoring, measurement, analysis and evaluation",
             "description": "Determine what, how, when to monitor and measure ISMS performance."},
            {"id": "9.2", "title": "Internal audit",
             "description": "Conduct internal audits at planned intervals to assess ISMS conformance."},
            {"id": "9.3", "title": "Management review",
             "description": "Top management reviews the ISMS at planned intervals for suitability and effectiveness."},
        ]
    },
    "10": {
        "title": "Improvement",
        "controls": [
            {"id": "10.1", "title": "Continual improvement",
             "description": "Continually improve the suitability, adequacy, and effectiveness of the ISMS."},
            {"id": "10.2", "title": "Nonconformity and corrective action",
             "description": "React to nonconformities, take corrective actions, and review effectiveness."},
        ]
    },
}

ANNEX_A = {
    "A.5": {
        "title": "Organizational Controls",
        "controls": [
            {"id": "A.5.1",  "title": "Policies for information security"},
            {"id": "A.5.2",  "title": "Information security roles and responsibilities"},
            {"id": "A.5.3",  "title": "Segregation of duties"},
            {"id": "A.5.4",  "title": "Management responsibilities"},
            {"id": "A.5.5",  "title": "Contact with authorities"},
            {"id": "A.5.6",  "title": "Contact with special interest groups"},
            {"id": "A.5.7",  "title": "Threat intelligence"},
            {"id": "A.5.8",  "title": "Information security in project management"},
            {"id": "A.5.9",  "title": "Inventory of information and other associated assets"},
            {"id": "A.5.10", "title": "Acceptable use of information and associated assets"},
            {"id": "A.5.11", "title": "Return of assets"},
            {"id": "A.5.12", "title": "Classification of information"},
            {"id": "A.5.13", "title": "Labelling of information"},
            {"id": "A.5.14", "title": "Information transfer"},
            {"id": "A.5.15", "title": "Access control"},
            {"id": "A.5.16", "title": "Identity management"},
            {"id": "A.5.17", "title": "Authentication information"},
            {"id": "A.5.18", "title": "Access rights"},
            {"id": "A.5.19", "title": "Information security in supplier relationships"},
            {"id": "A.5.20", "title": "Addressing information security within supplier agreements"},
            {"id": "A.5.21", "title": "Managing information security in the ICT supply chain"},
            {"id": "A.5.22", "title": "Monitoring, review and change management of supplier services"},
            {"id": "A.5.23", "title": "Information security for use of cloud services"},
            {"id": "A.5.24", "title": "Information security incident management planning and preparation"},
            {"id": "A.5.25", "title": "Assessment and decision on information security events"},
            {"id": "A.5.26", "title": "Response to information security incidents"},
            {"id": "A.5.27", "title": "Learning from information security incidents"},
            {"id": "A.5.28", "title": "Collection of evidence"},
            {"id": "A.5.29", "title": "Information security during disruption"},
            {"id": "A.5.30", "title": "ICT readiness for business continuity"},
            {"id": "A.5.31", "title": "Legal, statutory, regulatory and contractual requirements"},
            {"id": "A.5.32", "title": "Intellectual property rights"},
            {"id": "A.5.33", "title": "Protection of records"},
            {"id": "A.5.34", "title": "Privacy and protection of personal information (PII)"},
            {"id": "A.5.35", "title": "Independent review of information security"},
            {"id": "A.5.36", "title": "Compliance with policies, rules and standards for IS"},
            {"id": "A.5.37", "title": "Documented operating procedures"},
        ]
    },
    "A.6": {
        "title": "People Controls",
        "controls": [
            {"id": "A.6.1", "title": "Screening"},
            {"id": "A.6.2", "title": "Terms and conditions of employment"},
            {"id": "A.6.3", "title": "Information security awareness, education and training"},
            {"id": "A.6.4", "title": "Disciplinary process"},
            {"id": "A.6.5", "title": "Responsibilities after termination or change of employment"},
            {"id": "A.6.6", "title": "Confidentiality or non-disclosure agreements"},
            {"id": "A.6.7", "title": "Remote working"},
            {"id": "A.6.8", "title": "Information security event reporting"},
        ]
    },
    "A.7": {
        "title": "Physical Controls",
        "controls": [
            {"id": "A.7.1",  "title": "Physical security perimeters"},
            {"id": "A.7.2",  "title": "Physical entry"},
            {"id": "A.7.3",  "title": "Securing offices, rooms and facilities"},
            {"id": "A.7.4",  "title": "Physical security monitoring"},
            {"id": "A.7.5",  "title": "Protecting against physical and environmental threats"},
            {"id": "A.7.6",  "title": "Working in secure areas"},
            {"id": "A.7.7",  "title": "Clear desk and clear screen"},
            {"id": "A.7.8",  "title": "Equipment siting and protection"},
            {"id": "A.7.9",  "title": "Security of assets off-premises"},
            {"id": "A.7.10", "title": "Storage media"},
            {"id": "A.7.11", "title": "Supporting utilities"},
            {"id": "A.7.12", "title": "Cabling security"},
            {"id": "A.7.13", "title": "Equipment maintenance"},
            {"id": "A.7.14", "title": "Secure disposal or re-use of equipment"},
        ]
    },
    "A.8": {
        "title": "Technological Controls",
        "controls": [
            {"id": "A.8.1",  "title": "User endpoint devices"},
            {"id": "A.8.2",  "title": "Privileged access rights"},
            {"id": "A.8.3",  "title": "Information access restriction"},
            {"id": "A.8.4",  "title": "Access to source code"},
            {"id": "A.8.5",  "title": "Secure authentication"},
            {"id": "A.8.6",  "title": "Capacity management"},
            {"id": "A.8.7",  "title": "Protection against malware"},
            {"id": "A.8.8",  "title": "Management of technical vulnerabilities"},
            {"id": "A.8.9",  "title": "Configuration management"},
            {"id": "A.8.10", "title": "Information deletion"},
            {"id": "A.8.11", "title": "Data masking"},
            {"id": "A.8.12", "title": "Data leakage prevention"},
            {"id": "A.8.13", "title": "Information backup"},
            {"id": "A.8.14", "title": "Redundancy of information processing facilities"},
            {"id": "A.8.15", "title": "Logging"},
            {"id": "A.8.16", "title": "Monitoring activities"},
            {"id": "A.8.17", "title": "Clock synchronisation"},
            {"id": "A.8.18", "title": "Use of privileged utility programs"},
            {"id": "A.8.19", "title": "Installation of software on operational systems"},
            {"id": "A.8.20", "title": "Networks security"},
            {"id": "A.8.21", "title": "Security of network services"},
            {"id": "A.8.22", "title": "Segregation of networks"},
            {"id": "A.8.23", "title": "Web filtering"},
            {"id": "A.8.24", "title": "Use of cryptography"},
            {"id": "A.8.25", "title": "Secure development life cycle"},
            {"id": "A.8.26", "title": "Application security requirements"},
            {"id": "A.8.27", "title": "Secure system architecture and engineering principles"},
            {"id": "A.8.28", "title": "Secure coding"},
            {"id": "A.8.29", "title": "Security testing in development and acceptance"},
            {"id": "A.8.30", "title": "Outsourced development"},
            {"id": "A.8.31", "title": "Separation of development, test and production environments"},
            {"id": "A.8.32", "title": "Change management"},
            {"id": "A.8.33", "title": "Test information"},
            {"id": "A.8.34", "title": "Protection of information systems during audit testing"},
        ]
    },
}
