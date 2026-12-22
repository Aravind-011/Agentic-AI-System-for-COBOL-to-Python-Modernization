"""Python conversion generated from COBOL program CIINQ.

Verified behavior is executable; unresolved source behavior is explicit.
"""

PROGRAM_NAME = 'CIINQ'
COBOL_SOURCE_FILE = 'CIINQ.cobol.txt'

# COBOL fields and their original PIC clauses.
COBOL_FIELDS = {
    'CUSTOMER-FILE-RECORD': {'python_name': 'CUSTOMER_FILE_RECORD', 'pic_clause': 'X(434)', 'level': 1, 'source_line': 30},
    'WS-PROGRAM-SWITCHES': {'python_name': 'WS_PROGRAM_SWITCHES', 'pic_clause': None, 'level': 1, 'source_line': 33},
    'WS-CUSTMAST-STATUS': {'python_name': 'WS_CUSTMAST_STATUS', 'pic_clause': 'X(02)', 'level': 5, 'source_line': 34},
    'WS-AI-PROCESS-STATUS': {'python_name': 'WS_AI_PROCESS_STATUS', 'pic_clause': 'X(02)', 'level': 5, 'source_line': 38},
    'WS-USER-CHOICE': {'python_name': 'WS_USER_CHOICE', 'pic_clause': 'X(01)', 'level': 5, 'source_line': 41},
    'WS-INQUIRY-ABORTED-SW': {'python_name': 'WS_INQUIRY_ABORTED_SW', 'pic_clause': 'X(01)', 'level': 5, 'source_line': 46},
    'WS-INPUT-FIELDS': {'python_name': 'WS_INPUT_FIELDS', 'pic_clause': None, 'level': 1, 'source_line': 49},
    'WS-INQUIRY-ID': {'python_name': 'WS_INQUIRY_ID', 'pic_clause': '9(10)', 'level': 5, 'source_line': 50},
    'WS-ADDITIONAL-CUSTOMER-DATA': {'python_name': 'WS_ADDITIONAL_CUSTOMER_DATA', 'pic_clause': None, 'level': 1, 'source_line': 57},
    'WS-ACCOUNT-BALANCE': {'python_name': 'WS_ACCOUNT_BALANCE', 'pic_clause': 'S9(13)V99', 'level': 5, 'source_line': 58},
    'WS-LAST-TRANSACTION-DATE': {'python_name': 'WS_LAST_TRANSACTION_DATE', 'pic_clause': '9(08)', 'level': 5, 'source_line': 59},
    'WS-LAST-TRANSACTION-AMT': {'python_name': 'WS_LAST_TRANSACTION_AMT', 'pic_clause': 'S9(11)V99', 'level': 5, 'source_line': 60},
    'WS-TOTAL-TRANSACTIONS': {'python_name': 'WS_TOTAL_TRANSACTIONS', 'pic_clause': '9(05)', 'level': 5, 'source_line': 61},
    'WS-CUSTOMER-SEGMENT': {'python_name': 'WS_CUSTOMER_SEGMENT', 'pic_clause': 'X(20)', 'level': 5, 'source_line': 62},
    'WS-PREF-COMM-CHANNEL': {'python_name': 'WS_PREF_COMM_CHANNEL', 'pic_clause': 'X(10)', 'level': 5, 'source_line': 63},
    'WS-ENROLLMENT-DATE': {'python_name': 'WS_ENROLLMENT_DATE', 'pic_clause': '9(08)', 'level': 5, 'source_line': 64},
    'WS-AI-INSIGHTS-DATA': {'python_name': 'WS_AI_INSIGHTS_DATA', 'pic_clause': None, 'level': 1, 'source_line': 67},
    'WS-AI-PERSONALIZED-MESSAGE': {'python_name': 'WS_AI_PERSONALIZED_MESSAGE', 'pic_clause': 'X(120)', 'level': 5, 'source_line': 68},
    'WS-AI-NEXT-BEST-ACTION': {'python_name': 'WS_AI_NEXT_BEST_ACTION', 'pic_clause': 'X(100)', 'level': 5, 'source_line': 69},
    'WS-AI-CHURN-PROBABILITY': {'python_name': 'WS_AI_CHURN_PROBABILITY', 'pic_clause': '9(03)', 'level': 5, 'source_line': 70},
    'WS-AI-LIFETIME-VALUE': {'python_name': 'WS_AI_LIFETIME_VALUE', 'pic_clause': 'S9(13)V99', 'level': 5, 'source_line': 71},
    'WS-AI-SENTIMENT-SCORE': {'python_name': 'WS_AI_SENTIMENT_SCORE', 'pic_clause': 'S9(03)', 'level': 5, 'source_line': 72},
    'WS-AI-PRODUCT-RECOMMEND': {'python_name': 'WS_AI_PRODUCT_RECOMMEND', 'pic_clause': 'X(80)', 'level': 5, 'source_line': 73},
    'WS-DISPLAY-SCREEN': {'python_name': 'WS_DISPLAY_SCREEN', 'pic_clause': None, 'level': 1, 'source_line': 75},
    'DISP-LINE-1': {'python_name': 'DISP_LINE_1', 'pic_clause': None, 'level': 5, 'source_line': 76},
    'FILLER': {'python_name': 'FILLER', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 77},
    'DISP-CUST-ID': {'python_name': 'DISP_CUST_ID', 'pic_clause': '9(10)', 'level': 10, 'source_line': 78},
    'FILLER': {'python_name': 'FILLER_2', 'pic_clause': 'X(02)', 'level': 10, 'source_line': 79},
    'DISP-CUST-NAME': {'python_name': 'DISP_CUST_NAME', 'pic_clause': 'X(50)', 'level': 10, 'source_line': 80},
    'DISP-LINE-2': {'python_name': 'DISP_LINE_2', 'pic_clause': None, 'level': 5, 'source_line': 81},
    'FILLER': {'python_name': 'FILLER_3', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 82},
    'DISP-ADDR': {'python_name': 'DISP_ADDR', 'pic_clause': 'X(70)', 'level': 10, 'source_line': 83},
    'DISP-LINE-3': {'python_name': 'DISP_LINE_3', 'pic_clause': None, 'level': 5, 'source_line': 84},
    'FILLER': {'python_name': 'FILLER_4', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 85},
    'DISP-STATUS': {'python_name': 'DISP_STATUS', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 86},
    'FILLER': {'python_name': 'FILLER_5', 'pic_clause': 'X(05)', 'level': 10, 'source_line': 87},
    'DISP-RISK': {'python_name': 'DISP_RISK', 'pic_clause': '999', 'level': 10, 'source_line': 88},
    'DISP-LINE-4': {'python_name': 'DISP_LINE_4', 'pic_clause': None, 'level': 5, 'source_line': 89},
    'FILLER': {'python_name': 'FILLER_6', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 90},
    'DISP-SEGMENT': {'python_name': 'DISP_SEGMENT', 'pic_clause': 'X(20)', 'level': 10, 'source_line': 91},
    'FILLER': {'python_name': 'FILLER_7', 'pic_clause': 'X(05)', 'level': 10, 'source_line': 92},
    'DISP-PREF-CHANNEL': {'python_name': 'DISP_PREF_CHANNEL', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 93},
    'DISP-LINE-5': {'python_name': 'DISP_LINE_5', 'pic_clause': None, 'level': 5, 'source_line': 94},
    'FILLER': {'python_name': 'FILLER_8', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 95},
    'DISP-BALANCE': {'python_name': 'DISP_BALANCE', 'pic_clause': '$$,$$$,$$$,$$9', 'level': 10, 'source_line': 96},
    'FILLER': {'python_name': 'FILLER_9', 'pic_clause': 'X(05)', 'level': 10, 'source_line': 97},
    'DISP-LAST-TX-DATE': {'python_name': 'DISP_LAST_TX_DATE', 'pic_clause': '99/99/9999', 'level': 10, 'source_line': 98},
    'FILLER': {'python_name': 'FILLER_10', 'pic_clause': 'X(03)', 'level': 10, 'source_line': 99},
    'DISP-LAST-TX-AMT': {'python_name': 'DISP_LAST_TX_AMT', 'pic_clause': '$$,$$$,$$9', 'level': 10, 'source_line': 100},
    'DISP-LINE-6': {'python_name': 'DISP_LINE_6', 'pic_clause': None, 'level': 5, 'source_line': 101},
    'FILLER': {'python_name': 'FILLER_11', 'pic_clause': 'X(10)', 'level': 10, 'source_line': 102},
    'DISP-TX-COUNT': {'python_name': 'DISP_TX_COUNT', 'pic_clause': '9(05)', 'level': 10, 'source_line': 103},
    'FILLER': {'python_name': 'FILLER_12', 'pic_clause': 'X(05)', 'level': 10, 'source_line': 104},
    'DISP-ENROLL-DATE': {'python_name': 'DISP_ENROLL_DATE', 'pic_clause': '99/99/9999', 'level': 10, 'source_line': 105},
    'WS-AI-DISPLAY-SCREEN': {'python_name': 'WS_AI_DISPLAY_SCREEN', 'pic_clause': None, 'level': 1, 'source_line': 107},
    'AI-DISP-LINE-1': {'python_name': 'AI_DISP_LINE_1', 'pic_clause': None, 'level': 5, 'source_line': 108},
    'FILLER': {'python_name': 'FILLER_13', 'pic_clause': 'X(20)', 'level': 10, 'source_line': 109},
    'AI-DISP-CUST-ID': {'python_name': 'AI_DISP_CUST_ID', 'pic_clause': '9(10)', 'level': 10, 'source_line': 110},
    'AI-DISP-LINE-2': {'python_name': 'AI_DISP_LINE_2', 'pic_clause': None, 'level': 5, 'source_line': 111},
    'FILLER': {'python_name': 'FILLER_14', 'pic_clause': 'X(20)', 'level': 10, 'source_line': 112},
    'AI-DISP-MESSAGE': {'python_name': 'AI_DISP_MESSAGE', 'pic_clause': 'X(120)', 'level': 10, 'source_line': 113},
    'AI-DISP-LINE-3': {'python_name': 'AI_DISP_LINE_3', 'pic_clause': None, 'level': 5, 'source_line': 114},
    'FILLER': {'python_name': 'FILLER_15', 'pic_clause': 'X(20)', 'level': 10, 'source_line': 115},
    'AI-DISP-NBA': {'python_name': 'AI_DISP_NBA', 'pic_clause': 'X(100)', 'level': 10, 'source_line': 116},
    'AI-DISP-LINE-4': {'python_name': 'AI_DISP_LINE_4', 'pic_clause': None, 'level': 5, 'source_line': 117},
    'FILLER': {'python_name': 'FILLER_16', 'pic_clause': 'X(20)', 'level': 10, 'source_line': 118},
    'AI-DISP-CHURN': {'python_name': 'AI_DISP_CHURN', 'pic_clause': '9(03)', 'level': 10, 'source_line': 119},
    'FILLER': {'python_name': 'FILLER_17', 'pic_clause': 'X(01)', 'level': 10, 'source_line': 120},
    'FILLER': {'python_name': 'FILLER_18', 'pic_clause': 'X(05)', 'level': 10, 'source_line': 121},
    'AI-DISP-LTV': {'python_name': 'AI_DISP_LTV', 'pic_clause': '$$,$$$,$$$,$$9', 'level': 10, 'source_line': 122},
    'AI-DISP-LINE-5': {'python_name': 'AI_DISP_LINE_5', 'pic_clause': None, 'level': 5, 'source_line': 123},
    'FILLER': {'python_name': 'FILLER_19', 'pic_clause': 'X(20)', 'level': 10, 'source_line': 124},
    'AI-DISP-SENTIMENT': {'python_name': 'AI_DISP_SENTIMENT', 'pic_clause': 'Z99', 'level': 10, 'source_line': 125},
    'FILLER': {'python_name': 'FILLER_20', 'pic_clause': 'X(05)', 'level': 10, 'source_line': 126},
    'AI-DISP-PRODUCT': {'python_name': 'AI_DISP_PRODUCT', 'pic_clause': 'X(80)', 'level': 10, 'source_line': 127},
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

from decimal import Decimal


class UnsupportedCobolRuleError(RuntimeError):
    """Raised when CIINQ reaches behavior requiring an external contract."""


class CustomerNotFoundError(LookupError):
    """READ INVALID KEY equivalent; file status remains available to callers."""

    def __init__(self, customer_id, file_status="23"):
        super().__init__(f"CUSTOMER ID '{customer_id}' NOT FOUND ON MASTER FILE.")
        self.customer_id = customer_id
        self.file_status = file_status


class CustomerMasterFile:
    """Indexed-file adapter for the source OPEN INPUT, READ, and CLOSE flow."""

    def __init__(self, records=None, open_status="00"):
        self.records = dict(records or {})
        self.open_status = open_status
        self.file_status = "00"
        self.opened = False
        self.closed = False

    def open_input(self):
        self.file_status = self.open_status
        self.opened = self.file_status == "00"
        return self.opened

    def read(self, customer_id):
        if not self.opened:
            self.file_status = "35"
            raise CustomerNotFoundError(customer_id, self.file_status)
        if customer_id not in self.records:
            self.file_status = "23"
            raise CustomerNotFoundError(customer_id, self.file_status)
        self.file_status = "00"
        return dict(self.records[customer_id])

    def close(self):
        self.closed = True


def _number(value, default=0):
    if value is None or value == "":
        return default
    return Decimal(str(value))


def process_ai_insights(customer_record, account_data):
    """Convert paragraph 2500 EVALUATE TRUE and verified MOVE branches.

    CIINQ uses RANDOM and SECONDS-FROM-MIDNIGHT to create account display data.
    The source does not define a reproducible external-data contract, so tests
    and callers supply those values explicitly through account_data.
    """
    risk_score = int(customer_record.get("CM-AI-RISK-SCORE", 0))
    if risk_score < 30:
        insight = {
            "message": "Customer is a highly valued and engaged individual. High potential for long-term loyalty.",
            "next_best_action": "Proactively offer new premium service features and exclusive benefits.",
            "churn_probability": 5,
            "lifetime_value": Decimal("150000.00"),
            "sentiment_score": 85,
            "product_recommend": "Advanced Financial Planning Tool",
            "customer_segment": "Premium",
            "pref_comm_channel": "EMAIL",
            "enrollment_date": 20180515,
        }
    elif risk_score < 70:
        insight = {
            "message": "Customer shows stable engagement. There is opportunity for deeper relationship building.",
            "next_best_action": "Suggest personalized financial wellness resources and explore additional product needs.",
            "churn_probability": 25,
            "lifetime_value": Decimal("75000.00"),
            "sentiment_score": 40,
            "product_recommend": "Investment Starter Pack",
            "customer_segment": "Standard",
            "pref_comm_channel": "SMS",
            "enrollment_date": 20200821,
        }
    else:
        insight = {
            "message": "Customer engagement is low, indicating potential churn risk. Immediate outreach is recommended.",
            "next_best_action": "Initiate a proactive retention campaign with a personalized support call and special offer.",
            "churn_probability": 70,
            "lifetime_value": Decimal("25000.00"),
            "sentiment_score": -30,
            "product_recommend": "Customer Loyalty Program Enrollment",
            "customer_segment": "Emerging",
            "pref_comm_channel": "PHONE",
            "enrollment_date": 20220110,
        }
    required = {"account_balance", "last_transaction_date", "last_transaction_amount", "total_transactions"}
    missing = required - set(account_data)
    if missing:
        raise UnsupportedCobolRuleError(
            "CIINQ RANDOM-derived account display data requires supplied fields: " + ", ".join(sorted(missing))
        )
    insight.update({
        "account_balance": _number(account_data["account_balance"]),
        "last_transaction_date": int(account_data["last_transaction_date"]),
        "last_transaction_amount": _number(account_data["last_transaction_amount"]),
        "total_transactions": int(account_data["total_transactions"]),
        "ai_process_status": "00",
    })
    return insight


def move_common_display_fields(customer_record, insights):
    """Convert paragraph 4100 MOVE and EVALUATE display-field logic."""
    status = customer_record.get("CM-STATUS", "")
    display_status = {"A": "ACTIVE", "D": "DORMANT", "C": "CLOSED"}.get(status, "UNKNOWN")
    date_value = str(insights["last_transaction_date"]).zfill(8)
    enrollment = str(insights["enrollment_date"]).zfill(8)
    return {
        "DISP-CUST-ID": customer_record.get("CM-CUSTOMER-ID"),
        "DISP-CUST-NAME": f"{str(customer_record.get('CM-FIRST-NAME', '')).strip()} {str(customer_record.get('CM-LAST-NAME', '')).strip()}",
        "DISP-ADDR": customer_record.get("CM-ADDR1-LINE1", ""),
        "DISP-STATUS": display_status,
        "DISP-RISK": customer_record.get("CM-AI-RISK-SCORE", 0),
        "DISP-SEGMENT": insights["customer_segment"],
        "DISP-PREF-CHANNEL": insights["pref_comm_channel"],
        "DISP-BALANCE": insights["account_balance"],
        "DISP-LAST-TX-DATE": f"{date_value[4:6]}/{date_value[6:8]}/{date_value[0:4]}",
        "DISP-LAST-TX-AMT": insights["last_transaction_amount"],
        "DISP-TX-COUNT": insights["total_transactions"],
        "DISP-ENROLL-DATE": f"{enrollment[4:6]}/{enrollment[6:8]}/{enrollment[0:4]}",
    }


def select_menu(choice, display_fields, customer_record, insights):
    """Convert 4000- DISPLAY menu EVALUATE and return selected output."""
    choice = str(choice).upper()
    if choice == "1":
        return {"action": "BASIC", "display": display_fields}
    if choice == "2":
        return {"action": "AI_INSIGHTS", "display": insights}
    if choice == "3":
        return {"action": "FULL_PROFILE", "display": {**display_fields, **insights}}
    if choice == "X":
        return {"action": "EXIT", "display": {}}
    return {"action": "INVALID", "display": {}}


def inquire_customer(customer_id, master_file, choices=("X",), account_data=None):
    """Run the verified CIINQ inquiry path without mutation operations."""
    aborted = False
    if not master_file.open_input():
        return {"status": "OPEN_ERROR", "file_status": master_file.file_status, "aborted": True}
    try:
        if int(customer_id) == 0:
            aborted = True
            return {"status": "ABORTED", "aborted": True}
        try:
            customer_record = master_file.read(int(customer_id))
        except CustomerNotFoundError as error:
            return {"status": "NOT_FOUND", "file_status": error.file_status, "error": str(error), "aborted": False}
        if account_data is None:
            raise UnsupportedCobolRuleError(
                "CIINQ account display values are produced by COBOL RANDOM expressions; provide account_data."
            )
        insights = process_ai_insights(customer_record, account_data)
        display_fields = move_common_display_fields(customer_record, insights)
        menu_results = [select_menu(choice, display_fields, customer_record, insights) for choice in choices]
        return {"status": "FOUND", "file_status": "00", "record": customer_record,
                "insights": insights, "display": display_fields, "menu_results": menu_results,
                "aborted": aborted}
    finally:
        master_file.close()
