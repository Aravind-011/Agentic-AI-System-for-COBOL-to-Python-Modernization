"""Python conversion generated from COBOL program CIADD.

Verified behavior is executable; unresolved source behavior is explicit.
"""

PROGRAM_NAME = 'CIADD'
COBOL_SOURCE_FILE = 'CIADD.cobol.txt'

# COBOL fields and their original PIC clauses.
COBOL_FIELDS = {
    'CUSTOMER-FILE-RECORD': {'python_name': 'CUSTOMER_FILE_RECORD', 'pic_clause': 'X(434)', 'level': 1, 'source_line': 40},
    'WS-PROGRAM-SWITCHES': {'python_name': 'WS_PROGRAM_SWITCHES', 'pic_clause': None, 'level': 1, 'source_line': 43},
    'WS-CUSTMAST-STATUS': {'python_name': 'WS_CUSTMAST_STATUS', 'pic_clause': 'X(02)', 'level': 5, 'source_line': 44},
    'WS-VALIDATION-FLAG': {'python_name': 'WS_VALIDATION_FLAG', 'pic_clause': 'X(01)', 'level': 5, 'source_line': 48},
    'WS-DATE-VALID-FLAG': {'python_name': 'WS_DATE_VALID_FLAG', 'pic_clause': 'X(01)', 'level': 5, 'source_line': 51},
    'WS-SCREEN-INPUT': {'python_name': 'WS_SCREEN_INPUT', 'pic_clause': None, 'level': 1, 'source_line': 55},
    'SCR-LAST-NAME': {'python_name': 'SCR_LAST_NAME', 'pic_clause': 'X(25)', 'level': 5, 'source_line': 56},
    'SCR-FIRST-NAME': {'python_name': 'SCR_FIRST_NAME', 'pic_clause': 'X(25)', 'level': 5, 'source_line': 57},
    'SCR-MIDDLE-INITIAL': {'python_name': 'SCR_MIDDLE_INITIAL', 'pic_clause': 'X(01)', 'level': 5, 'source_line': 58},
    'SCR-DATE-OF-BIRTH': {'python_name': 'SCR_DATE_OF_BIRTH', 'pic_clause': 'X(10)', 'level': 5, 'source_line': 59},
    'SCR-TAX-ID': {'python_name': 'SCR_TAX_ID', 'pic_clause': 'X(12)', 'level': 5, 'source_line': 60},
    'SCR-PHONE-NUMBER': {'python_name': 'SCR_PHONE_NUMBER', 'pic_clause': 'X(15)', 'level': 5, 'source_line': 61},
    'SCR-EMAIL-ADDRESS': {'python_name': 'SCR_EMAIL_ADDRESS', 'pic_clause': 'X(50)', 'level': 5, 'source_line': 62},
    'SCR-EMPLOYMENT-STATUS': {'python_name': 'SCR_EMPLOYMENT_STATUS', 'pic_clause': 'X(20)', 'level': 5, 'source_line': 63},
    'SCR-ANNUAL-INCOME': {'python_name': 'SCR_ANNUAL_INCOME', 'pic_clause': '9(10)', 'level': 5, 'source_line': 64},
    'SCR-NUMBER-DEPENDENTS': {'python_name': 'SCR_NUMBER_DEPENDENTS', 'pic_clause': '9(02)', 'level': 5, 'source_line': 65},
    'SCR-PREFERRED-CONTACT': {'python_name': 'SCR_PREFERRED_CONTACT', 'pic_clause': 'X(10)', 'level': 5, 'source_line': 66},
    'SCR-ADDR1-LINE1': {'python_name': 'SCR_ADDR1_LINE1', 'pic_clause': 'X(40)', 'level': 5, 'source_line': 70},
    'SCR-ADDR1-LINE2': {'python_name': 'SCR_ADDR1_LINE2', 'pic_clause': 'X(40)', 'level': 5, 'source_line': 71},
    'SCR-ADDR1-CITY': {'python_name': 'SCR_ADDR1_CITY', 'pic_clause': 'X(30)', 'level': 5, 'source_line': 72},
    'SCR-ADDR1-STATE': {'python_name': 'SCR_ADDR1_STATE', 'pic_clause': 'X(02)', 'level': 5, 'source_line': 73},
    'SCR-ADDR1-ZIP': {'python_name': 'SCR_ADDR1_ZIP', 'pic_clause': 'X(10)', 'level': 5, 'source_line': 74},
    'WS-CALCULATION-FIELDS': {'python_name': 'WS_CALCULATION_FIELDS', 'pic_clause': None, 'level': 1, 'source_line': 76},
    'WS-AI-WELLBEING-SCORE': {'python_name': 'WS_AI_WELLBEING_SCORE', 'pic_clause': '9(03)', 'level': 5, 'source_line': 77},
    'WS-NEW-CUSTOMER-ID': {'python_name': 'WS_NEW_CUSTOMER_ID', 'pic_clause': '9(10)', 'level': 5, 'source_line': 78},
    'WS-LAST-CUSTOMER-ID': {'python_name': 'WS_LAST_CUSTOMER_ID', 'pic_clause': '9(10)', 'level': 5, 'source_line': 79},
    'WS-ERROR-MESSAGE': {'python_name': 'WS_ERROR_MESSAGE', 'pic_clause': 'X(75)', 'level': 5, 'source_line': 80},
    'WS-CURRENT-DATE': {'python_name': 'WS_CURRENT_DATE', 'pic_clause': '9(08)', 'level': 5, 'source_line': 81},
    'WS-DATE-DOB-NUMERIC': {'python_name': 'WS_DATE_DOB_NUMERIC', 'pic_clause': '9(08)', 'level': 5, 'source_line': 82},
    'WS-DATE-DOB-YYYMMDD': {'python_name': 'WS_DATE_DOB_YYYMMDD', 'pic_clause': None, 'level': 5, 'source_line': 83},
    'WS-DOB-YEAR': {'python_name': 'WS_DOB_YEAR', 'pic_clause': '9(04)', 'level': 10, 'source_line': 84},
    'WS-DOB-MONTH': {'python_name': 'WS_DOB_MONTH', 'pic_clause': '9(02)', 'level': 10, 'source_line': 85},
    'WS-DOB-DAY': {'python_name': 'WS_DOB_DAY', 'pic_clause': '9(02)', 'level': 10, 'source_line': 86},
    'WS-AGE': {'python_name': 'WS_AGE', 'pic_clause': '9(03)', 'level': 5, 'source_line': 87},
    'WS-VALID-STATE-CODE': {'python_name': 'WS_VALID_STATE_CODE', 'pic_clause': 'X(01)', 'level': 5, 'source_line': 88},
    'WS-AI-CONTEXT-PAYLOAD': {'python_name': 'WS_AI_CONTEXT_PAYLOAD', 'pic_clause': None, 'level': 1, 'source_line': 92},
    'WS-CONTEXT-PROMPT': {'python_name': 'WS_CONTEXT_PROMPT', 'pic_clause': 'X(200)', 'level': 5, 'source_line': 93},
    'WS-CONTEXT-DATA-BLOB': {'python_name': 'WS_CONTEXT_DATA_BLOB', 'pic_clause': 'X(4000)', 'level': 5, 'source_line': 94},
    'WS-AI-RESPONSE-PAYLOAD': {'python_name': 'WS_AI_RESPONSE_PAYLOAD', 'pic_clause': None, 'level': 1, 'source_line': 95},
    'LS-AI-INSIGHT': {'python_name': 'LS_AI_INSIGHT', 'pic_clause': 'X(100)', 'level': 5, 'source_line': 96},
    'LS-AI-CONFIDENCE': {'python_name': 'LS_AI_CONFIDENCE', 'pic_clause': '9(03)', 'level': 5, 'source_line': 97},
    'LS-AI-RECOMMENDATION': {'python_name': 'LS_AI_RECOMMENDATION', 'pic_clause': 'X(200)', 'level': 5, 'source_line': 98},
    'LS-AI-WELLBEING-METRIC': {'python_name': 'LS_AI_WELLBEING_METRIC', 'pic_clause': '9(03)', 'level': 5, 'source_line': 99},
    'LS-AI-FRAUD-ALERT': {'python_name': 'LS_AI_FRAUD_ALERT', 'pic_clause': 'X(01)', 'level': 5, 'source_line': 100},
    'LS-AI-PERSONALIZATION': {'python_name': 'LS_AI_PERSONALIZATION', 'pic_clause': 'X(100)', 'level': 5, 'source_line': 103},
    'WS-LOG-ENTRY-DATA': {'python_name': 'WS_LOG_ENTRY_DATA', 'pic_clause': None, 'level': 1, 'source_line': 105},
    'WS-LOG-TIMESTAMP': {'python_name': 'WS_LOG_TIMESTAMP', 'pic_clause': 'X(20)', 'level': 5, 'source_line': 106},
    'WS-LOG-LEVEL': {'python_name': 'WS_LOG_LEVEL', 'pic_clause': 'X(10)', 'level': 5, 'source_line': 107},
    'WS-LOG-MESSAGE': {'python_name': 'WS_LOG_MESSAGE', 'pic_clause': 'X(150)', 'level': 5, 'source_line': 108},
    'CUSTOMER-MASTER-RECORD': {'python_name': 'CUSTOMER_MASTER_RECORD', 'pic_clause': None, 'level': 1, 'source_line': 10},
    'CM-CUSTOMER-ID': {'python_name': 'CM_CUSTOMER_ID', 'pic_clause': '9(10)', 'level': 5, 'source_line': 11},
    'CM-PERSONAL-DETAILS': {'python_name': 'CM_PERSONAL_DETAILS', 'pic_clause': None, 'level': 5, 'source_line': 12},
    'CM-LAST-NAME': {'python_name': 'CM_LAST_NAME', 'pic_clause': 'X(25)', 'level': 10, 'source_line': 13},
    'CM-FIRST-NAME': {'python_name': 'CM_FIRST_NAME', 'pic_clause': 'X(25)', 'level': 10, 'source_line': 14},
    'CM-MIDDLE-INITIAL': {'python_name': 'CM_MIDDLE_INITIAL', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 15},
    'CM-DATE-OF-BIRTH': {'python_name': 'CM_DATE_OF_BIRTH', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 16},
    'CM-GENDER': {'python_name': 'CM_GENDER', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 17},
    'CM-MARITAL-STATUS': {'python_name': 'CM_MARITAL_STATUS', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 22},
    'CM-NATIONALITY': {'python_name': 'CM_NATIONALITY', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 28},
    'CM-LANG-PREFERENCE': {'python_name': 'CM_LANG_PREFERENCE', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 29},
    'CM-TAX-ID': {'python_name': 'CM_TAX_ID', 'pic_clause': 'X(12)', 'level': 10, 'source_line': 30},
    'CM-ADDRESS-MAILING': {'python_name': 'CM_ADDRESS_MAILING', 'pic_clause': None, 'level': 5, 'source_line': 31},
    'CM-ADDR1-LINE1': {'python_name': 'CM_ADDR1_LINE1', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 32},
    'CM-ADDR1-LINE2': {'python_name': 'CM_ADDR1_LINE2', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 33},
    'CM-ADDR1-CITY': {'python_name': 'CM_ADDR1_CITY', 'pic_clause': 'X(30)', 'level': 10, 'source_line': 34},
    'CM-ADDR1-STATE': {'python_name': 'CM_ADDR1_STATE', 'pic_clause': 'X(02)', 'level': 10, 'source_line': 35},
    'CM-ADDR1-ZIP': {'python_name': 'CM_ADDR1_ZIP', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 36},
    'CM-ADDR1-COUNTRY': {'python_name': 'CM_ADDR1_COUNTRY', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 37},
    'CM-ADDRESS-PHYSICAL': {'python_name': 'CM_ADDRESS_PHYSICAL', 'pic_clause': None, 'level': 5, 'source_line': 38},
    'CM-ADDR2-LINE1': {'python_name': 'CM_ADDR2_LINE1', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 39},
    'CM-ADDR2-LINE2': {'python_name': 'CM_ADDR2_LINE2', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 40},
    'CM-ADDR2-CITY': {'python_name': 'CM_ADDR2_CITY', 'pic_clause': 'X(30)', 'level': 10, 'source_line': 41},
    'CM-ADDR2-STATE': {'python_name': 'CM_ADDR2_STATE', 'pic_clause': 'X(02)', 'level': 10, 'source_line': 42},
    'CM-ADDR2-ZIP': {'python_name': 'CM_ADDR2_ZIP', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 43},
    'CM-ADDR2-COUNTRY': {'python_name': 'CM_ADDR2_COUNTRY', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 44},
    'CM-CONTACT-INFO': {'python_name': 'CM_CONTACT_INFO', 'pic_clause': None, 'level': 5, 'source_line': 45},
    'CM-PHONE-HOME': {'python_name': 'CM_PHONE_HOME', 'pic_clause': 'X(15)', 'level': 10, 'source_line': 46},
    'CM-PHONE-MOBILE': {'python_name': 'CM_PHONE_MOBILE', 'pic_clause': 'X(15)', 'level': 10, 'source_line': 47},
    'CM-PHONE-WORK': {'python_name': 'CM_PHONE_WORK', 'pic_clause': 'X(15)', 'level': 10, 'source_line': 48},
    'CM-EMAIL-ADDRESS': {'python_name': 'CM_EMAIL_ADDRESS', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 49},
    'CM-EMAIL-SECONDARY': {'python_name': 'CM_EMAIL_SECONDARY', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 50},
    'CM-PREF-COMM-METHOD': {'python_name': 'CM_PREF_COMM_METHOD', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 51},
    'CM-EMPLOYMENT-DETAILS': {'python_name': 'CM_EMPLOYMENT_DETAILS', 'pic_clause': None, 'level': 5, 'source_line': 56},
    'CM-OCCUPATION': {'python_name': 'CM_OCCUPATION', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 57},
    'CM-EMPLOYER-NAME': {'python_name': 'CM_EMPLOYER_NAME', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 58},
    'CM-EMPLOYER-ADDR-LINE1': {'python_name': 'CM_EMPLOYER_ADDR_LINE1', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 59},
    'CM-EMPLOYER-ADDR-CITY': {'python_name': 'CM_EMPLOYER_ADDR_CITY', 'pic_clause': 'X(30)', 'level': 10, 'source_line': 60},
    'CM-EMPLOYER-ADDR-STATE': {'python_name': 'CM_EMPLOYER_ADDR_STATE', 'pic_clause': 'X(02)', 'level': 10, 'source_line': 61},
    'CM-EMPLOYER-ADDR-ZIP': {'python_name': 'CM_EMPLOYER_ADDR_ZIP', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 62},
    'CM-EMPLOYMENT-STATUS': {'python_name': 'CM_EMPLOYMENT_STATUS', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 63},
    'CM-FINANCIAL-PROFILE': {'python_name': 'CM_FINANCIAL_PROFILE', 'pic_clause': None, 'level': 5, 'source_line': 69},
    'CM-ANNUAL-INCOME': {'python_name': 'CM_ANNUAL_INCOME', 'pic_clause': '9(12)V99', 'level': 10, 'source_line': 70},
    'CM-NET-WORTH': {'python_name': 'CM_NET_WORTH', 'pic_clause': 'S9(15)V99', 'level': 10, 'source_line': 71},
    'CM-PRIMARY-ACCOUNT-ID': {'python_name': 'CM_PRIMARY_ACCOUNT_ID', 'pic_clause': '9(10)', 'level': 10, 'source_line': 72},
    'CM-TOTAL-BALANCES': {'python_name': 'CM_TOTAL_BALANCES', 'pic_clause': 'S9(15)V99', 'level': 10, 'source_line': 73},
    'CM-LAST-TRANS-DATE': {'python_name': 'CM_LAST_TRANS_DATE', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 74},
    'CM-BANK-RELATIONSHIP': {'python_name': 'CM_BANK_RELATIONSHIP', 'pic_clause': None, 'level': 5, 'source_line': 75},
    'CM-OPEN-DATE': {'python_name': 'CM_OPEN_DATE', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 76},
    'CM-CUSTOMER-TYPE': {'python_name': 'CM_CUSTOMER_TYPE', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 77},
    'CM-STATUS': {'python_name': 'CM_STATUS', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 82},
    'CM-RM-ID': {'python_name': 'CM_RM_ID', 'pic_clause': '9(08)', 'level': 10, 'source_line': 87},
    'CM-OPEN-BRANCH-ID': {'python_name': 'CM_OPEN_BRANCH_ID', 'pic_clause': '9(05)', 'level': 10, 'source_line': 88},
    'CM-PRODUCT-COUNT': {'python_name': 'CM_PRODUCT_COUNT', 'pic_clause': '9(03)', 'level': 10, 'source_line': 89},
    'CM-LAST-ACTIVITY-DATE': {'python_name': 'CM_LAST_ACTIVITY_DATE', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 90},
    'CM-LOYALTY-POINTS': {'python_name': 'CM_LOYALTY_POINTS', 'pic_clause': '9(09)', 'level': 10, 'source_line': 91},
    'CM-AI-INSIGHTS': {'python_name': 'CM_AI_INSIGHTS', 'pic_clause': None, 'level': 5, 'source_line': 92},
    'CM-AI-RISK-SCORE': {'python_name': 'CM_AI_RISK_SCORE', 'pic_clause': '9(03)', 'level': 10, 'source_line': 93},
    'CM-AI-SERVICE-PREDICTOR': {'python_name': 'CM_AI_SERVICE_PREDICTOR', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 94},
    'CM-AI-PREF-PRODUCTS': {'python_name': 'CM_AI_PREF_PRODUCTS', 'pic_clause': 'X(100)', 'level': 10, 'source_line': 98},
    'CM-AI-COMM-CHANNEL-SCORE': {'python_name': 'CM_AI_COMM_CHANNEL_SCORE', 'pic_clause': '9(02)', 'level': 10, 'source_line': 99},
    'CM-AI-SENTIMENT-LAST-INT': {'python_name': 'CM_AI_SENTIMENT_LAST_INT', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 100},
    'CM-AI-LIFECYCLE-STAGE': {'python_name': 'CM_AI_LIFECYCLE_STAGE', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 104},
    'CM-AI-CHURN-PROBABILITY': {'python_name': 'CM_AI_CHURN_PROBABILITY', 'pic_clause': '9(03)', 'level': 10, 'source_line': 109},
    'CM-AI-NEXT-BEST-ACTION': {'python_name': 'CM_AI_NEXT_BEST_ACTION', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 110},
    'CM-AUDIT-INFO': {'python_name': 'CM_AUDIT_INFO', 'pic_clause': None, 'level': 5, 'source_line': 111},
    'CM-CREATED-DATE': {'python_name': 'CM_CREATED_DATE', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 112},
    'CM-CREATED-BY-USER': {'python_name': 'CM_CREATED_BY_USER', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 113},
    'CM-LAST-UPDATED-DATE': {'python_name': 'CM_LAST_UPDATED_DATE', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 114},
    'CM-LAST-UPDATED-BY-USER': {'python_name': 'CM_LAST_UPDATED_BY_USER', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 115},
    'CM-RECORD-VERSION': {'python_name': 'CM_RECORD_VERSION', 'pic_clause': '9(03)', 'level': 10, 'source_line': 116},
    'CM-FILLER': {'python_name': 'CM_FILLER', 'pic_clause': 'X(100)', 'level': 5, 'source_line': 117},
    'CUSTOMER-MASTER-RECORD': {'python_name': 'CUSTOMER_MASTER_RECORD_2', 'pic_clause': None, 'level': 1, 'source_line': 10},
    'CM-CUSTOMER-ID': {'python_name': 'CM_CUSTOMER_ID_2', 'pic_clause': '9(10)', 'level': 5, 'source_line': 11},
    'CM-PERSONAL-DETAILS': {'python_name': 'CM_PERSONAL_DETAILS_2', 'pic_clause': None, 'level': 5, 'source_line': 12},
    'CM-LAST-NAME': {'python_name': 'CM_LAST_NAME_2', 'pic_clause': 'X(25)', 'level': 10, 'source_line': 13},
    'CM-FIRST-NAME': {'python_name': 'CM_FIRST_NAME_2', 'pic_clause': 'X(25)', 'level': 10, 'source_line': 14},
    'CM-MIDDLE-INITIAL': {'python_name': 'CM_MIDDLE_INITIAL_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 15},
    'CM-DATE-OF-BIRTH': {'python_name': 'CM_DATE_OF_BIRTH_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 16},
    'CM-GENDER': {'python_name': 'CM_GENDER_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 17},
    'CM-MARITAL-STATUS': {'python_name': 'CM_MARITAL_STATUS_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 22},
    'CM-NATIONALITY': {'python_name': 'CM_NATIONALITY_2', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 28},
    'CM-LANG-PREFERENCE': {'python_name': 'CM_LANG_PREFERENCE_2', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 29},
    'CM-TAX-ID': {'python_name': 'CM_TAX_ID_2', 'pic_clause': 'X(12)', 'level': 10, 'source_line': 30},
    'CM-ADDRESS-MAILING': {'python_name': 'CM_ADDRESS_MAILING_2', 'pic_clause': None, 'level': 5, 'source_line': 31},
    'CM-ADDR1-LINE1': {'python_name': 'CM_ADDR1_LINE1_2', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 32},
    'CM-ADDR1-LINE2': {'python_name': 'CM_ADDR1_LINE2_2', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 33},
    'CM-ADDR1-CITY': {'python_name': 'CM_ADDR1_CITY_2', 'pic_clause': 'X(30)', 'level': 10, 'source_line': 34},
    'CM-ADDR1-STATE': {'python_name': 'CM_ADDR1_STATE_2', 'pic_clause': 'X(02)', 'level': 10, 'source_line': 35},
    'CM-ADDR1-ZIP': {'python_name': 'CM_ADDR1_ZIP_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 36},
    'CM-ADDR1-COUNTRY': {'python_name': 'CM_ADDR1_COUNTRY_2', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 37},
    'CM-ADDRESS-PHYSICAL': {'python_name': 'CM_ADDRESS_PHYSICAL_2', 'pic_clause': None, 'level': 5, 'source_line': 38},
    'CM-ADDR2-LINE1': {'python_name': 'CM_ADDR2_LINE1_2', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 39},
    'CM-ADDR2-LINE2': {'python_name': 'CM_ADDR2_LINE2_2', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 40},
    'CM-ADDR2-CITY': {'python_name': 'CM_ADDR2_CITY_2', 'pic_clause': 'X(30)', 'level': 10, 'source_line': 41},
    'CM-ADDR2-STATE': {'python_name': 'CM_ADDR2_STATE_2', 'pic_clause': 'X(02)', 'level': 10, 'source_line': 42},
    'CM-ADDR2-ZIP': {'python_name': 'CM_ADDR2_ZIP_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 43},
    'CM-ADDR2-COUNTRY': {'python_name': 'CM_ADDR2_COUNTRY_2', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 44},
    'CM-CONTACT-INFO': {'python_name': 'CM_CONTACT_INFO_2', 'pic_clause': None, 'level': 5, 'source_line': 45},
    'CM-PHONE-HOME': {'python_name': 'CM_PHONE_HOME_2', 'pic_clause': 'X(15)', 'level': 10, 'source_line': 46},
    'CM-PHONE-MOBILE': {'python_name': 'CM_PHONE_MOBILE_2', 'pic_clause': 'X(15)', 'level': 10, 'source_line': 47},
    'CM-PHONE-WORK': {'python_name': 'CM_PHONE_WORK_2', 'pic_clause': 'X(15)', 'level': 10, 'source_line': 48},
    'CM-EMAIL-ADDRESS': {'python_name': 'CM_EMAIL_ADDRESS_2', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 49},
    'CM-EMAIL-SECONDARY': {'python_name': 'CM_EMAIL_SECONDARY_2', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 50},
    'CM-PREF-COMM-METHOD': {'python_name': 'CM_PREF_COMM_METHOD_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 51},
    'CM-EMPLOYMENT-DETAILS': {'python_name': 'CM_EMPLOYMENT_DETAILS_2', 'pic_clause': None, 'level': 5, 'source_line': 56},
    'CM-OCCUPATION': {'python_name': 'CM_OCCUPATION_2', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 57},
    'CM-EMPLOYER-NAME': {'python_name': 'CM_EMPLOYER_NAME_2', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 58},
    'CM-EMPLOYER-ADDR-LINE1': {'python_name': 'CM_EMPLOYER_ADDR_LINE1_2', 'pic_clause': 'X(40)', 'level': 10, 'source_line': 59},
    'CM-EMPLOYER-ADDR-CITY': {'python_name': 'CM_EMPLOYER_ADDR_CITY_2', 'pic_clause': 'X(30)', 'level': 10, 'source_line': 60},
    'CM-EMPLOYER-ADDR-STATE': {'python_name': 'CM_EMPLOYER_ADDR_STATE_2', 'pic_clause': 'X(02)', 'level': 10, 'source_line': 61},
    'CM-EMPLOYER-ADDR-ZIP': {'python_name': 'CM_EMPLOYER_ADDR_ZIP_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 62},
    'CM-EMPLOYMENT-STATUS': {'python_name': 'CM_EMPLOYMENT_STATUS_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 63},
    'CM-FINANCIAL-PROFILE': {'python_name': 'CM_FINANCIAL_PROFILE_2', 'pic_clause': None, 'level': 5, 'source_line': 69},
    'CM-ANNUAL-INCOME': {'python_name': 'CM_ANNUAL_INCOME_2', 'pic_clause': '9(12)V99', 'level': 10, 'source_line': 70},
    'CM-NET-WORTH': {'python_name': 'CM_NET_WORTH_2', 'pic_clause': 'S9(15)V99', 'level': 10, 'source_line': 71},
    'CM-PRIMARY-ACCOUNT-ID': {'python_name': 'CM_PRIMARY_ACCOUNT_ID_2', 'pic_clause': '9(10)', 'level': 10, 'source_line': 72},
    'CM-TOTAL-BALANCES': {'python_name': 'CM_TOTAL_BALANCES_2', 'pic_clause': 'S9(15)V99', 'level': 10, 'source_line': 73},
    'CM-LAST-TRANS-DATE': {'python_name': 'CM_LAST_TRANS_DATE_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 74},
    'CM-BANK-RELATIONSHIP': {'python_name': 'CM_BANK_RELATIONSHIP_2', 'pic_clause': None, 'level': 5, 'source_line': 75},
    'CM-OPEN-DATE': {'python_name': 'CM_OPEN_DATE_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 76},
    'CM-CUSTOMER-TYPE': {'python_name': 'CM_CUSTOMER_TYPE_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 77},
    'CM-STATUS': {'python_name': 'CM_STATUS_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 82},
    'CM-RM-ID': {'python_name': 'CM_RM_ID_2', 'pic_clause': '9(08)', 'level': 10, 'source_line': 87},
    'CM-OPEN-BRANCH-ID': {'python_name': 'CM_OPEN_BRANCH_ID_2', 'pic_clause': '9(05)', 'level': 10, 'source_line': 88},
    'CM-PRODUCT-COUNT': {'python_name': 'CM_PRODUCT_COUNT_2', 'pic_clause': '9(03)', 'level': 10, 'source_line': 89},
    'CM-LAST-ACTIVITY-DATE': {'python_name': 'CM_LAST_ACTIVITY_DATE_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 90},
    'CM-LOYALTY-POINTS': {'python_name': 'CM_LOYALTY_POINTS_2', 'pic_clause': '9(09)', 'level': 10, 'source_line': 91},
    'CM-AI-INSIGHTS': {'python_name': 'CM_AI_INSIGHTS_2', 'pic_clause': None, 'level': 5, 'source_line': 92},
    'CM-AI-RISK-SCORE': {'python_name': 'CM_AI_RISK_SCORE_2', 'pic_clause': '9(03)', 'level': 10, 'source_line': 93},
    'CM-AI-SERVICE-PREDICTOR': {'python_name': 'CM_AI_SERVICE_PREDICTOR_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 94},
    'CM-AI-PREF-PRODUCTS': {'python_name': 'CM_AI_PREF_PRODUCTS_2', 'pic_clause': 'X(100)', 'level': 10, 'source_line': 98},
    'CM-AI-COMM-CHANNEL-SCORE': {'python_name': 'CM_AI_COMM_CHANNEL_SCORE_2', 'pic_clause': '9(02)', 'level': 10, 'source_line': 99},
    'CM-AI-SENTIMENT-LAST-INT': {'python_name': 'CM_AI_SENTIMENT_LAST_INT_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 100},
    'CM-AI-LIFECYCLE-STAGE': {'python_name': 'CM_AI_LIFECYCLE_STAGE_2', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 104},
    'CM-AI-CHURN-PROBABILITY': {'python_name': 'CM_AI_CHURN_PROBABILITY_2', 'pic_clause': '9(03)', 'level': 10, 'source_line': 109},
    'CM-AI-NEXT-BEST-ACTION': {'python_name': 'CM_AI_NEXT_BEST_ACTION_2', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 110},
    'CM-AUDIT-INFO': {'python_name': 'CM_AUDIT_INFO_2', 'pic_clause': None, 'level': 5, 'source_line': 111},
    'CM-CREATED-DATE': {'python_name': 'CM_CREATED_DATE_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 112},
    'CM-CREATED-BY-USER': {'python_name': 'CM_CREATED_BY_USER_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 113},
    'CM-LAST-UPDATED-DATE': {'python_name': 'CM_LAST_UPDATED_DATE_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 114},
    'CM-LAST-UPDATED-BY-USER': {'python_name': 'CM_LAST_UPDATED_BY_USER_2', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 115},
    'CM-RECORD-VERSION': {'python_name': 'CM_RECORD_VERSION_2', 'pic_clause': '9(03)', 'level': 10, 'source_line': 116},
    'CM-FILLER': {'python_name': 'CM_FILLER_2', 'pic_clause': 'X(100)', 'level': 5, 'source_line': 117},
}

# COBOL copybook dependencies.
COPYBOOKS = ['CPCI01']

class UnsupportedCobolRuleError(RuntimeError):
    """Raised when CIADD reaches behavior not defined by the supplied source."""


class DuplicateCustomerIdError(RuntimeError):
    """Raised when WRITE CUSTOMER-FILE-RECORD returns INVALID KEY."""


class CustomerInput:
    """Values accepted by paragraph 2000-ACCEPT-CUSTOMER-DATA."""

    def __init__(self, **values):
        # Keep the original COBOL names as the public input keys.
        self.values = dict(values)

    def get(self, name, default=""):
        return self.values.get(name, default)


class CustomerMasterFile:
    """Small indexed-file adapter used by the generated tests.

    The COBOL source defines OPEN, START, READ PREVIOUS, WRITE and CLOSE, but
    does not define a portable Python persistence format.  Records are therefore
    supplied as a dictionary and are not written to an invented database.
    """

    def __init__(self, records=None, open_status="00"):
        self.records = dict(records or {})
        self.open_status = open_status
        self.file_status = "00"
        self.opened = False
        self.closed = False

    def open_io(self):
        self.file_status = self.open_status
        self.opened = self.file_status == "00"
        return self.opened

    def last_customer_id(self):
        if not self.records:
            # Exact CIADD fallback in 4000-GENERATE-CUSTOMER-ID.
            self.file_status = "23"
            return 9999999999
        self.file_status = "00"
        return max(self.records)

    def write(self, customer_id, record):
        if customer_id in self.records:
            self.file_status = "22"
            return False
        self.records[customer_id] = dict(record)
        self.file_status = "00"
        return True

    def close(self):
        self.closed = True


def _text(value):
    return "" if value is None else str(value).strip()


def _numeric(value):
    return _text(value).isdigit()


def _set_error(state, message):
    # COBOL moves each error into one WS-ERROR-MESSAGE field; the last failing
    # paragraph therefore becomes the displayed message.
    state["error_message"] = message
    state["validation_passed"] = False


def _derive_age(input_data, current_date):
    date_text = _text(input_data.get("SCR-DATE-OF-BIRTH"))
    # CIADD displays YYYY-MM-DD and then slices out the three numeric parts.
    # Its simultaneous `NOT NUMERIC` check is contradictory because COBOL treats
    # the two hyphens as nonnumeric.  We follow the explicit format/slicing
    # behavior and leave this contradiction documented for source review.
    if (len(date_text) != 10 or date_text[4:5] != "-" or
            date_text[7:8] != "-" or
            not (date_text[0:4] + date_text[5:7] + date_text[8:10]).isdigit()):
        return 0, False
    year, month, day = int(date_text[0:4]), int(date_text[5:7]), int(date_text[8:10])
    if month < 1 or month > 12 or day < 1 or day > 31:
        return 0, False
    dob_numeric = int(f"{year:04d}{month:02d}{day:02d}")
    # This follows COMPUTE WS-AGE = INTEGER((current-date - dob)/10000).
    age = int((int(current_date) - dob_numeric) / 10000)
    return age, True


def _validate_name_fields(input_data, state):
    last_name = _text(input_data.get("SCR-LAST-NAME"))
    first_name = _text(input_data.get("SCR-FIRST-NAME"))
    if not last_name:
        _set_error(state, "ERROR: LAST NAME CANNOT BE BLANK.")
    if not first_name:
        _set_error(state, "ERROR: FIRST NAME CANNOT BE BLANK.")
    if len(last_name) < 2:
        _set_error(state, "ERROR: LAST NAME TOO SHORT.")
    if len(first_name) < 2:
        _set_error(state, "ERROR: FIRST NAME TOO SHORT.")


def _validate_identifier_fields(input_data, state, age, date_valid):
    if not date_valid:
        _set_error(state, "ERROR: INVALID DATE OF BIRTH FORMAT (YYYY-MM-DD).")
    elif age < 18:
        _set_error(state, "ERROR: APPLICANT MUST BE AT LEAST 18 YEARS OLD.")
    tax_id = _text(input_data.get("SCR-TAX-ID"))
    if not tax_id or len(tax_id) < 9:
        _set_error(state, "ERROR: TAX ID IS REQUIRED AND MUST BE AT LEAST 9 CHARACTERS.")
    elif not tax_id[:9].isdigit():
        _set_error(state, "ERROR: TAX ID (first 9 chars) MUST BE NUMERIC.")


def _validate_contact_fields(input_data, state, email_validator):
    phone = _text(input_data.get("SCR-PHONE-NUMBER"))
    if not phone or len(phone) < 10:
        _set_error(state, "ERROR: PHONE NUMBER IS REQUIRED AND MUST BE AT LEAST 10 DIGITS.")
    email = _text(input_data.get("SCR-EMAIL-ADDRESS"))
    if not email or len(email) < 5:
        _set_error(state, "ERROR: INVALID EMAIL ADDRESS FORMAT.")
    elif email_validator is None:
        # The source calls TEST-DATE-FORMAT and ZEROFILLED.  Their semantics are
        # absent, so a caller must provide the policy instead of this converter
        # guessing a regular expression.
        raise UnsupportedCobolRuleError(
            "CIADD email validation uses TEST-DATE-FORMAT/ZEROFILLED at source lines 254-257; provide email_validator."
        )
    elif not email_validator(email):
        _set_error(state, "ERROR: INVALID EMAIL ADDRESS FORMAT.")


def _validate_financial_demographic(input_data, state):
    employment = _text(input_data.get("SCR-EMPLOYMENT-STATUS"))
    if not employment:
        _set_error(state, "ERROR: EMPLOYMENT STATUS IS REQUIRED.")
    income = input_data.get("SCR-ANNUAL-INCOME")
    if not _numeric(income) or int(income) < 10000:
        _set_error(state, "ERROR: ANNUAL INCOME MUST BE NUMERIC AND AT LEAST 10000.")
    dependents = input_data.get("SCR-NUMBER-DEPENDENTS")
    if (not _numeric(dependents) or int(dependents) < 0 or int(dependents) > 15):
        _set_error(state, "ERROR: NUMBER OF DEPENDENTS MUST BE NUMERIC (0-15).")


def _validate_address_fields(input_data, state):
    required = ("SCR-ADDR1-LINE1", "SCR-ADDR1-CITY", "SCR-ADDR1-STATE", "SCR-ADDR1-ZIP")
    if any(not _text(input_data.get(name)) for name in required):
        _set_error(state, "ERROR: ALL PRIMARY ADDRESS FIELDS ARE REQUIRED.")
    state_code = _text(input_data.get("SCR-ADDR1-STATE"))
    if len(state_code) != 2:
        _set_error(state, "ERROR: STATE MUST BE A 2-LETTER ABBREVIATION.")
    zip_code = _text(input_data.get("SCR-ADDR1-ZIP"))
    if not zip_code.isdigit() or len(zip_code) not in (5, 10):
        _set_error(state, "ERROR: ZIP CODE MUST BE 5 OR 10 DIGITS NUMERIC.")
    if state_code not in {"NY", "CA", "TX", "FL", "IL", "PA"}:
        _set_error(state, "ERROR: PROVIDED STATE ABBREVIATION IS NOT RECOGNIZED.")


def validate_customer(input_data, current_date, email_validator=None):
    """Convert paragraphs 2500 and 3000-3600 that have verified semantics."""
    age, date_valid = _derive_age(input_data, current_date)
    state = {"validation_passed": True, "error_message": "", "age": age}
    _validate_name_fields(input_data, state)
    _validate_identifier_fields(input_data, state, age, date_valid)
    _validate_contact_fields(input_data, state, email_validator)
    _validate_financial_demographic(input_data, state)
    _validate_address_fields(input_data, state)
    preferred = _text(input_data.get("SCR-PREFERRED-CONTACT")).upper()
    if preferred not in {"EMAIL", "PHONE", "MAIL"}:
        _set_error(state, "ERROR: INVALID PREFERRED CONTACT METHOD.")
    return state


def generate_customer_id(master_file):
    """Convert 4000-GENERATE-CUSTOMER-ID, including indexed-file fallback."""
    if not master_file.opened:
        raise RuntimeError("CUSTOMER-MASTER-FILE must be open before START")
    return master_file.last_customer_id() + 1


def _require_ai_response(ai_response):
    if ai_response is None:
        raise UnsupportedCobolRuleError(
            "CIADD CALL AI-INTEGRATION-LAYER at source line 348 has no supplied integration contract."
        )
    required = {"wellbeing_metric", "personalization", "fraud_detected"}
    missing = required - set(ai_response)
    if missing:
        raise ValueError(f"AI response is missing source-defined fields: {sorted(missing)}")


def _build_customer_record(input_data, age, customer_id, ai_response):
    """Convert the verified MOVE statements in paragraph 6000."""
    fraud = bool(ai_response["fraud_detected"])
    return {
        "CM-CUSTOMER-ID": customer_id,
        "CM-LAST-NAME": input_data.get("SCR-LAST-NAME"),
        "CM-FIRST-NAME": input_data.get("SCR-FIRST-NAME"),
        "CM-MIDDLE-INITIAL": input_data.get("SCR-MIDDLE-INITIAL"),
        "CM-DATE-OF-BIRTH": input_data.get("SCR-DATE-OF-BIRTH"),
        "CM-AGE": age,
        "CM-TAX-ID": input_data.get("SCR-TAX-ID"),
        "CM-PHONE-NUMBER": input_data.get("SCR-PHONE-NUMBER"),
        "CM-EMAIL-ADDRESS": input_data.get("SCR-EMAIL-ADDRESS"),
        "CM-EMPLOYMENT-STATUS": input_data.get("SCR-EMPLOYMENT-STATUS"),
        "CM-ANNUAL-INCOME": input_data.get("SCR-ANNUAL-INCOME"),
        "CM-NUMBER-DEPENDENTS": input_data.get("SCR-NUMBER-DEPENDENTS"),
        "CM-PREFERRED-CONTACT": input_data.get("SCR-PREFERRED-CONTACT"),
        "CM-ADDR1-LINE1": input_data.get("SCR-ADDR1-LINE1"),
        "CM-ADDR1-LINE2": input_data.get("SCR-ADDR1-LINE2"),
        "CM-ADDR1-CITY": input_data.get("SCR-ADDR1-CITY"),
        "CM-ADDR1-STATE": input_data.get("SCR-ADDR1-STATE"),
        "CM-ADDR1-ZIP": input_data.get("SCR-ADDR1-ZIP"),
        "CM-AI-RISK-SCORE": ai_response["wellbeing_metric"],
        "CM-AI-RECOMMENDATION": ai_response["personalization"],
        "CM-FRAUD-FLAG": fraud,
        "CM-ACCOUNT-STATUS": "PENDING REVIEW - AI FRAUD ALERT" if fraud else "ACTIVE",
        "CM-IS-ACTIVE": True,
    }


def create_customer(input_data, master_file, current_date, ai_response=None, email_validator=None):
    """Run the verified CIADD creation path and return the written record."""
    if not master_file.open_io():
        raise RuntimeError("CRITICAL ERROR: FAILED TO OPEN CUSTOMER MASTER FILE")
    try:
        validation = validate_customer(input_data, current_date, email_validator)
        if not validation["validation_passed"]:
            return {"status": "VALIDATION_FAILED", "error_message": validation["error_message"]}
        customer_id = generate_customer_id(master_file)
        _require_ai_response(ai_response)
        if ai_response["fraud_detected"]:
            return {"status": "VALIDATION_FAILED", "error_message": "WARNING: AI FRAUD ALERT - FURTHER REVIEW REQUIRED."}
        record = _build_customer_record(input_data, validation["age"], customer_id, ai_response)
        if not master_file.write(customer_id, record):
            raise DuplicateCustomerIdError(f"ERROR: CUSTOMER ID {customer_id} ALREADY EXISTS - DATA INTEGRITY ISSUE.")
        return {"status": "WRITTEN", "customer_id": customer_id, "record": record}
    finally:
        master_file.close()


def run_program(input_data, master_file, current_date, ai_response=None, email_validator=None):
    """Public entry point for the converted CIADD program."""
    return create_customer(input_data, master_file, current_date, ai_response, email_validator)
