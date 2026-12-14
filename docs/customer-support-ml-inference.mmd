flowchart TB
    USER["User / Postman<br/>API Client"]

    subgraph AWS["AWS Cloud — us-east-1"]
        COGNITO["Amazon Cognito<br/>User Pool<br/>Hosted UI + OAuth 2.0 PKCE"]

        subgraph API["API Layer"]
            APIGW["Amazon API Gateway<br/>REST API — CustomerSupportTicketAPI<br/>POST /classify"]
            AUTH["Cognito User Pool Authorizer<br/>Validate ID Token"]
        end

        LAMBDA["AWS Lambda<br/>CustomerSupportTicketClassifier<br/>Python"]

        subgraph SAGEMAKER["Amazon SageMaker"]
            ENDPOINT["SageMaker Real-Time Endpoint<br/>customer-support-classifier-endpoint"]
            MODEL["Trained ML Model<br/>TF-IDF + Logistic Regression"]
        end

        S3[("Amazon S3<br/>ayn-sagemaker-np<br/>model-artifacts/model.tar.gz")]

        subgraph IAM["AWS IAM"]
            LAMBDA_ROLE["Lambda Execution Role<br/>sagemaker:InvokeEndpoint"]
            SM_ROLE["SageMaker Execution Role<br/>Model artifact access"]
        end

        CW["Amazon CloudWatch<br/>Logs and Monitoring"]
    end

    USER -->|"1. Sign in"| COGNITO
    COGNITO -->|"2. Return ID Token"| USER
    USER -->|"3. POST /classify<br/>Authorization: Bearer ID Token"| APIGW
    APIGW --> AUTH
    AUTH -->|"4. Token validated"| LAMBDA
    LAMBDA -->|"5. InvokeEndpoint<br/>Ticket JSON"| ENDPOINT
    ENDPOINT -->|"6. Prediction"| LAMBDA
    LAMBDA -->|"7. Classification JSON"| APIGW
    APIGW -->|"8. HTTP response"| USER

    S3 -->|"Model artifact"| ENDPOINT
    LAMBDA_ROLE -.-> LAMBDA
    SM_ROLE -.-> ENDPOINT
    APIGW -.-> CW
    LAMBDA -.-> CW
    ENDPOINT -.-> CW

    classDef security fill:#e8f1ff,stroke:#3676c8,color:#17365d
    classDef compute fill:#fff1df,stroke:#d68a26,color:#69420b
    classDef storage fill:#e5f5e9,stroke:#39945a,color:#174d2a

    class COGNITO,AUTH security
    class LAMBDA,ENDPOINT,MODEL compute
    class S3,CW storage
