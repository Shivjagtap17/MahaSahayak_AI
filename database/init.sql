-- ==================================
-- MAHASAHAYAK AI DATABASE
-- DAY 2 - DATABASE INITIALIZATION
-- ==================================

CREATE TABLE IF NOT EXISTS schemes (

    scheme_id BIGINT GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,

    scheme_code VARCHAR(100) UNIQUE NOT NULL,

    scheme_name VARCHAR(250) NOT NULL,

    department VARCHAR(150),

    category VARCHAR(100) NOT NULL,

    description TEXT,

    benefit_summary TEXT,

    official_source TEXT,

    verification_status VARCHAR(30)
        DEFAULT 'needs_review',

    source_checked_at DATE,

    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE IF NOT EXISTS eligibility_rules (

    rule_id BIGINT GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,

    scheme_id BIGINT NOT NULL,

    rule_description TEXT NOT NULL,

    verification_status VARCHAR(30)
        DEFAULT 'needs_review',

    source_reference TEXT,

    CONSTRAINT fk_scheme_rule
        FOREIGN KEY (scheme_id)
        REFERENCES schemes(scheme_id)
        ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS required_documents (

    document_id BIGINT GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,

    scheme_id BIGINT NOT NULL,

    document_name VARCHAR(200) NOT NULL,

    is_mandatory BOOLEAN DEFAULT TRUE,

    source_reference TEXT,

    CONSTRAINT fk_scheme_document
        FOREIGN KEY (scheme_id)
        REFERENCES schemes(scheme_id)
        ON DELETE CASCADE
);


-- ==================================
-- INSERT FIRST FARMER SCHEME
-- ==================================

INSERT INTO schemes (
    scheme_code,
    scheme_name,
    department,
    category,
    description,
    benefit_summary,
    official_source,
    verification_status,
    source_checked_at
)
VALUES (
    'PMKSY_PDMC_MH',
    'Pradhan Mantri Krishi Sinchayee Yojana - Per Drop More Crop',
    'Agriculture Department',
    'Irrigation',
    'Micro irrigation component covering drip and sprinkler irrigation.',
    'Portal displays 55 percent subsidy for small and marginal farmers and 45 percent for other farmers.',
    'https://mahadbt.maharashtra.gov.in/Farmer/SchemeData/SchemeData?str=E9DDFA703C38E51AF823840F3424F82E',
    'needs_review',
    CURRENT_DATE
)
ON CONFLICT (scheme_code) DO NOTHING;


-- ==================================
-- INSERT ELIGIBILITY INFORMATION
-- ==================================

INSERT INTO eligibility_rules (
    scheme_id,
    rule_description,
    source_reference
)
SELECT
    scheme_id,
    rule_description,
    'Official MahaDBT scheme details'
FROM schemes
CROSS JOIN (
    VALUES
    ('Aadhaar card is required according to the portal eligibility information.'),
    ('7/12 and 8-A certificates are required.'),
    ('SC/ST applicants require a caste certificate.'),
    ('Permanent electricity connection for the electric water pump is required.'),
    ('Previous benefit restrictions apply to the same survey number.'),
    ('Maximum eligible area displayed is 5 hectares.')
) AS rules(rule_description)
WHERE scheme_code = 'PMKSY_PDMC_MH'
AND NOT EXISTS (
    SELECT 1
    FROM eligibility_rules er
    WHERE er.scheme_id = schemes.scheme_id
      AND er.rule_description = rules.rule_description
);


-- ==================================
-- INSERT DOCUMENT CHECKLIST
-- ==================================

INSERT INTO required_documents (
    scheme_id,
    document_name,
    is_mandatory,
    source_reference
)
SELECT
    scheme_id,
    document_name,
    TRUE,
    'Official MahaDBT scheme details'
FROM schemes
CROSS JOIN (
    VALUES
    ('7/12 Certificate'),
    ('8-A Certificate'),
    ('Electricity Bill'),
    ('Purchase Invoice'),
    ('Pre-sanction Letter')
) AS documents(document_name)
WHERE scheme_code = 'PMKSY_PDMC_MH'
AND NOT EXISTS (
    SELECT 1
    FROM required_documents rd
    WHERE rd.scheme_id = schemes.scheme_id
      AND rd.document_name = documents.document_name
);