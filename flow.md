```mermaid
flowchart TD
    A["Passphrase Coach menu"] --> B["1. Check a passphrase"]
    A --> C["2. Questions and FAQ"]
    A --> D["3. Generate a passphrase"]
    A --> E["4. Quit"]

    B --> F["Check for at least 15 characters"]
    F --> G["Hash locally; send hash prefix to HIBP"]
    G --> H{"HIBP check completed?"}
    H -->|No| I["Show breach-check error"]
    H -->|Yes| J{"Length and HIBP results?"}
    J -->|Both pass| K["Show passing results"]
    J -->|One or both fail| L["Show failed result"]
    I --> M["Show zxcvbn score, estimated guesses, and any advice"]
    K --> M
    L --> M
    M --> AA["Show next step if needed"]
    AA --> BC["Return to menu"]

    C --> N["Load FAQ.csv"]
    N --> O{"Browse FAQ or ask a question?"}
    O -->|Browse| P["Show numbered questions"]
    P --> Q["Choose a number"]
    Q --> R["Show FAQ answer"]
    O -->|Ask| S["Type a question"]
    S --> T{"FAQ match found?"}
    T -->|Yes| R
    T -->|No| U["Suggest an example; show numbered questions"]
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