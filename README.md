# File Transfer Application

**A client–server file transfer program over TCP sockets in Python.** Clients can **upload** a file to the server, **download** a file from it, or **list** the files it stores.

## How it works

```mermaid
sequenceDiagram
    participant C as file_client.py
    participant S as file_server.py
    C->>S: command ("upload" / "download" / "list")
    alt upload
        C->>S: file name
        C->>S: 8-byte size + file bytes
        S-->>C: "OK"
    else download
        C->>S: file name
        S-->>C: "OK" + 8-byte size + file bytes (or an error)
    else list
        S-->>C: file names
    end
```

**Message framing.** TCP is a byte stream, so two `send()` calls can arrive in one `recv()`. Every text field is therefore sent as a 4-byte length followed by its UTF-8 bytes, and every file as an 8-byte size followed by its contents. The receiver always reads exactly the number of bytes it was told to expect ([`protocol.py`](protocol.py)).

**Safety.** The server keeps only the base file name, so a request such as `../../etc/passwd` cannot read or write outside `server_files/`. An error with one client is logged without stopping the server.

## Run it

Python 3, standard library only.

```bash
# terminal 1
python3 file_server.py          # listens on port 5001 (or: python3 file_server.py 6000)

# terminal 2
python3 file_client.py
# Enter server IP: 127.0.0.1
# Enter 'upload', 'download' or 'list': upload
# Enter path of file to upload: notes.pdf
```

Uploaded files are stored in `server_files/`, and downloaded files are saved in `client_files/`.

## Links

- **Repository:** https://github.com/HebaDaher/file-transfer-application
- **Author:** [Heba Daher](https://github.com/HebaDaher) · Computer Science, Canadian University Dubai

## More projects by Heba

- [VERA](https://github.com/HebaDaher/vera-study): graduation project: verifiable, human-confirmed AI-assisted research data analysis (study tool + prototypes)
- [Square POS Sales](https://github.com/HebaDaher/square-pos-showcase): multi-shop sales and expense platform on Square, with live sync, MFA, an audit trail and 200+ tests
- [Meal Planner & Ingredient Checker](https://github.com/HebaDaher/meal-planner): HCI project: allergen and sugar checking for real packaged food, with usability tracking
- [SheetSender](https://github.com/HebaDaher/sheetsender): hosted web app that sends consented customers email or WhatsApp messages from one Excel file per shop
- [AI Medicine Recommender](https://github.com/HebaDaher/-ai-searching-for-medicine-part2-): Prolog knowledge base + Flask: ranks medicines by how many symptoms they match
- [Independent Set](https://github.com/HebaDaher/independentset): NP-completeness proof and greedy vs brute-force visualizer
- [0/1 Knapsack Visualizer](https://github.com/HebaDaher/01knapsack): animated dynamic-programming table, traceback and greedy counterexample
- [HCI Study Tool](https://github.com/HebaDaher/hci-study): interactive lessons on business-function analysis and screen design
- [Configurable FSM in VHDL](https://github.com/raafehmd/BCS-307-Digital-Systems-Project) (team project, BCS 307 Digital Systems): ROM-driven finite-state-machine core with four controllers. I worked on the vending-machine controller and its testbench, the traffic-light testbench and the configuration ROM
- [StreamVault](https://github.com/HebaDaher/StreamVault) (team project, Database course, Spring 2026): streaming and analytics web app with Java Servlets/JSP, MySQL and MongoDB. Original repository by Sara Ammar
