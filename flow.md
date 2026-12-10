
```mermaid
flowchart TD
    A["Passphrase Coach menu"] --> B["1. Check a passphrase"]
    A --> C["2. Questions and FAQ"]
    A --> D["3. Generate a passphrase"]
    A --> E["4. Quit"]

    B --> F["Check for at least 15 characters"]
    F --> G["Hash locally; send hash prefix to HIBP"]
    G --> H{"HIBP check completed?"}
    H -->|No| I["Breach check failed. HIBP may be unavailable, or Passphrase Coach may need updating. Please try again later."]
    H -->|Yes| J{"15+ characters and no HIBP match?"}
    J -->|Yes| K["Report both checks passed"]
    J -->|No| L["Explain failed check; suggest new dice rolls"]
    K --> M["Show any zxcvbn advice"]
    L --> M
    I --> BC["Return to menu"]
    M --> BC

    C --> N["Load FAQ.csv"]
    N --> O{"Browse FAQ or ask a question?"}
    O -->|Browse| P["Show numbered questions"]
    P --> Q["Choose a number"]
    Q --> R["Show answer"]
    O -->|Ask| S["Type a question"]
    S --> T{"FAQ match found?"}
    T -->|Yes| R
    T -->|No| U["Explain no match; show numbered questions"]
    U --> Q
    R --> FC["Return to menu"]

    D --> V["Roll five virtual dice"]
    V --> W["Look up word in EFF list"]
    W --> X{"Six words collected?"}
    X -->|No| V
    X -->|Yes| Y["Show generated passphrase"]
    Y --> Z{"Check this passphrase?"}
    Z -->|Yes| F
    Z -->|No| GC["Return to menu"]
```

