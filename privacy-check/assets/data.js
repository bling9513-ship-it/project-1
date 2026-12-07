/* 프라이버시 3분 점검 — 데이터 계층
   진단 문항·법적 근거·수집 항목·위탁사 목록·문서 초안 생성기.
   모든 문구는 일반적인 실무 기준의 초안이며 법률 자문이 아닙니다. */

(function () {
  "use strict";

  var META = {
    name: "프라이버시 3분 점검",
    wordmark: "PrivacyCheck",
    tagline: "1인 사업자·소상공인을 위한 개인정보 처리 자가진단",
    updated: "2026-12-07",
    lawBasis: "2026. 9. 11. 시행 개인정보 보호법 및 2026. 10. 31. 시행 안전성 확보조치 기준 반영",
  };

  /* ── 사업자 유형 ─────────────────────────────────────────────── */

  var TYPES = [
    {
      id: "shop",
      name: "쇼핑몰·스마트스토어",
      short: "쇼핑몰",
      desc: "주문·배송·결제 정보를 다루는 온라인 판매",
      example: "카페24, 네이버 스마트스토어, 자사몰",
      serviceLabel: "온라인 스토어",
      defaultName: "달빛서점",
      defaultService: "달빛서점 온라인몰",
      defaultEmail: "help@dalbitbooks.kr",
      defaultPhone: "02-1234-5678",
      defaultHomepage: "https://dalbitbooks.kr",
      defaultItems: ["name", "phone", "address", "email", "order", "account", "inquiry"],
      formItems: ["name", "phone", "address", "email", "order", "account", "request", "inquiry", "log"],
      defaultVendors: ["cafe24", "tosspayments", "aligo", "cjlogistics"],
      defaultCookies: true,
      defaultMarketing: true,
    },
    {
      id: "saas",
      name: "앱·SaaS",
      short: "앱·SaaS",
      desc: "계정을 만들어 쓰는 웹·모바일 서비스",
      example: "구독형 웹앱, B2B 툴, 모바일 앱",
      serviceLabel: "서비스",
      defaultName: "모아랩",
      defaultService: "모아랩 워크스페이스",
      defaultEmail: "help@moalab.io",
      defaultPhone: "02-555-0142",
      defaultHomepage: "https://moalab.io",
      defaultItems: ["name", "email", "password", "phone", "company", "order", "log", "inquiry"],
      formItems: ["name", "email", "password", "phone", "company", "order", "log", "inquiry"],
      defaultVendors: ["aws", "tosspayments", "channel", "sentry"],
      defaultCookies: true,
      defaultMarketing: false,
    },
    {
      id: "booking",
      name: "오프라인 매장·예약",
      short: "예약",
      desc: "방문 예약과 현장 응대를 함께 하는 매장",
      example: "미용실, 공방, 클래스, 식당 예약",
      serviceLabel: "매장",
      defaultName: "결빛공방",
      defaultService: "결빛공방 예약",
      defaultEmail: "hello@gyeolbit.kr",
      defaultPhone: "031-777-2020",
      defaultHomepage: "https://gyeolbit.kr",
      defaultItems: ["name", "phone", "booking", "request", "inquiry"],
      defaultRetention: "1y",
      formItems: ["name", "phone", "email", "booking", "request", "inquiry", "log"],
      defaultVendors: ["naverbooking", "kakao", "aligo"],
      defaultCookies: false,
      defaultMarketing: true,
    },
    {
      id: "content",
      name: "1인 블로그·뉴스레터",
      short: "뉴스레터",
      desc: "구독자에게 글과 소식을 보내는 1인 미디어",
      example: "뉴스레터, 유료 구독 콘텐츠, 블로그",
      serviceLabel: "뉴스레터",
      defaultName: "천천히 읽기",
      defaultService: "천천히 읽기 뉴스레터",
      defaultEmail: "hello@slowread.kr",
      defaultPhone: "010-2222-7070",
      defaultHomepage: "https://slowread.kr",
      defaultItems: ["email", "name", "subscribe", "log"],
      formItems: ["email", "name", "phone", "subscribe", "log", "inquiry"],
      defaultVendors: ["stibee", "analytics"],
      defaultCookies: true,
      defaultMarketing: true,
    },
  ];

  /* ── 수집 항목 카탈로그 ──────────────────────────────────────── */

  var ITEMS = [
    { id: "name", label: "이름", required: true, purpose: "주문자·회원 확인", kind: "member",
      purposes: { shop: "주문자 확인, 배송지 확인", saas: "계정 소유자 확인", booking: "예약자 확인", content: "구독자 응대" } },
    { id: "phone", label: "휴대전화번호", required: true, purpose: "서비스 안내, 본인 확인", kind: "member",
      purposes: { shop: "주문·배송 안내, 본인 확인", saas: "본인 확인, 장애·결제 안내", booking: "예약 확인·변경 안내", content: "구독 문의 응대" } },
    { id: "address", label: "주소(배송지)", required: true, purpose: "상품 배송", kind: "member",
      purposes: { shop: "상품 배송", saas: "청구서·계약서 발송", booking: "방문 위치 안내", content: "우편 발송(선택)" } },
    { id: "email", label: "이메일", required: true, purpose: "계정 식별, 안내 발송", kind: "member",
      purposes: { shop: "주문 확인서·영수증 발송", saas: "계정 식별, 서비스 공지", booking: "예약 확인서 발송", content: "뉴스레터 발송, 구독 관리" } },
    { id: "password", label: "비밀번호", required: true, purpose: "계정 로그인", kind: "member" },
    { id: "company", label: "회사명·부서", required: false, purpose: "B2B 계정 관리, 세금계산서 발행", kind: "member",
      purposes: { shop: "사업자 구매 확인, 세금계산서 발행", saas: "B2B 계정 관리, 세금계산서 발행", booking: "단체 예약 관리", content: "제휴 문의 응대" } },
    { id: "order", label: "주문·결제 기록", required: true, purpose: "대금 결제, 환불 처리, 거래 증빙", kind: "order",
      purposes: { shop: "대금 결제, 환불·교환 처리, 거래 증빙", saas: "구독 결제, 환불 처리, 거래 증빙", booking: "예약금 결제, 취소·환불 처리", content: "유료 구독 결제, 환불 처리" } },
    { id: "account", label: "계좌·카드 정보", required: false, purpose: "결제 처리(결제대행사 위탁)", kind: "order" },
    { id: "booking", label: "예약 일시·방문 정보", required: true, purpose: "예약 접수 및 방문 안내", kind: "member" },
    { id: "request", label: "요청 사항(시술·주문 메모)", required: false, purpose: "서비스 준비, 응대 참고", kind: "inquiry" },
    { id: "inquiry", label: "문의 내용·상담 기록", required: false, purpose: "문의 답변, 분쟁 처리", kind: "inquiry" },
    { id: "subscribe", label: "구독 정보(수신 이메일)", required: true, purpose: "콘텐츠 발송, 구독 관리", kind: "subscribe" },
    { id: "log", label: "접속 기록·쿠키·기기 정보", required: false, purpose: "서비스 이용 분석, 보안 및 부정 이용 방지", kind: "auto",
      purposes: { shop: "방문 통계, 부정 주문 방지", saas: "이용 분석, 장애 대응, 부정 이용 방지", booking: "예약 이력 관리, 부정 예약 방지", content: "구독 통계, 발송 오류 확인" } },
  ];

  function itemById(id) {
    for (var i = 0; i < ITEMS.length; i += 1) {
      if (ITEMS[i].id === id) return ITEMS[i];
    }
    return null;
  }

  /* ── 위탁사 카탈로그 ─────────────────────────────────────────── */

  var VENDORS = [
    { id: "cafe24", name: "카페24", work: "온라인 쇼핑몰 호스팅 및 주문·회원 관리", overseas: false },
    { id: "tosspayments", name: "토스페이먼츠", work: "신용카드·간편결제 결제 처리", overseas: false },
    { id: "portone", name: "포트원(아임포트)", work: "결제 연동 및 결제 정보 관리", overseas: false },
    { id: "aligo", name: "알리고", work: "문자·카카오 알림톡 발송", overseas: false },
    { id: "stibee", name: "스티비", work: "이메일 뉴스레터 발송 및 구독자 관리", overseas: false },
    { id: "mailerlite", name: "메일러라이트", work: "이메일 뉴스레터 발송", overseas: true, country: "리투아니아" },
    { id: "cjlogistics", name: "CJ대한통운", work: "상품 배송 및 배송 조회", overseas: false },
    { id: "naverbooking", name: "네이버 예약", work: "온라인 예약 접수 및 알림", overseas: false },
    { id: "kakao", name: "카카오톡 채널", work: "예약 알림 및 고객 상담", overseas: false },
    { id: "channel", name: "채널톡", work: "고객 상담 채팅 운영", overseas: false },
    { id: "aws", name: "AWS(아마존 웹서비스)", work: "서비스 서버 운영 및 데이터 보관", overseas: true, country: "미국" },
    { id: "gcp", name: "Google Cloud", work: "서비스 서버 운영 및 데이터 보관", overseas: true, country: "미국" },
    { id: "sentry", name: "Sentry", work: "서비스 오류 수집 및 모니터링", overseas: true, country: "미국" },
    { id: "analytics", name: "Google Analytics", work: "이용 통계 분석", overseas: true, country: "미국" },
    { id: "excel", name: "구글 스프레드시트", work: "주문·상담 내역 정리", overseas: true, country: "미국" },
  ];

  function vendorById(id) {
    for (var i = 0; i < VENDORS.length; i += 1) {
      if (VENDORS[i].id === id) return VENDORS[i];
    }
    return null;
  }

  /* ── 진단 문항 12개 ──────────────────────────────────────────── */

  var QUESTIONS = [
    {
      id: "q1",
      group: "collect",
      weight: 3,
      title: "회원가입·주문서에서 정말 필요한 정보만 받고 있어요",
      hint:
        "이름·연락처·주소만으로도 주문과 배송이 됩니다. 생일, 직업, 결혼 여부처럼 서비스 제공과 관계없는 항목은 근거 없이 받지 않아야 합니다(개인정보 보호법 제16조).",
      options: [
        { key: "yes", label: "필요한 항목만 받아요", value: 1 },
        { key: "part", label: "불필요한 항목이 일부 남아 있어요", value: 0.5 },
        { key: "no", label: "이유 없이 여러 항목을 필수로 받아요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "수집 항목을 서비스에 필요한 것만 남기고, 이벤트·마케팅용 항목은 선택으로 분리하세요.",
        steps: [
          "가입·주문 폼에서 실제로 쓰지 않는 입력 칸을 지웁니다.",
          "마케팅에만 쓰는 항목은 '선택'으로 옮기고, 동의하지 않아도 진행되게 합니다.",
          "수집 항목이 바뀌면 처리방침의 수집 항목 표도 함께 고칩니다.",
        ],
        template: "items",
      },
      risk: {
        tag: "과태료",
        title: "필요 이상의 개인정보 수집",
        article: "개인정보 보호법 제16조",
        penalty: "처리 근거 없는 수집은 시정명령·과징금 대상이며, 동의를 받아도 불필요한 필수 항목은 분쟁의 원인이 됩니다.",
      },
    },
    {
      id: "q2",
      group: "collect",
      weight: 3,
      title: "필수 동의와 선택 동의를 따로 받고 있어요",
      hint:
        "선택 동의(마케팅 수신 등)를 거부해도 가입과 주문은 되어야 합니다. '전체 동의' 하나만 두면 동의 방법 위반 소지가 큽니다(개인정보 보호법 제22조).",
      options: [
        { key: "yes", label: "필수·선택을 나눠 각각 받아요", value: 1 },
        { key: "part", label: "나눴지만 선택을 거부하면 가입이 막혀요", value: 0.5 },
        { key: "no", label: "전체 동의 하나만 받아요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "동의서를 필수·선택 두 칸으로 나누고, 선택 미동의 상태로도 가입·주문이 끝나게 하세요.",
        steps: [
          "동의 체크박스를 최소 두 개로 분리합니다(필수 / 선택).",
          "선택 항목을 체크하지 않아도 '다음' 버튼이 동작하도록 확인합니다.",
          "선택 동의는 언제든 설정에서 철회할 수 있게 안내합니다.",
        ],
        template: "consent",
      },
      risk: {
        tag: "과태료",
        title: "동의 방법 위반·선택 동의 강요",
        article: "개인정보 보호법 제22조, 제75조",
        penalty: "동의 방법을 지키지 않으면 1천만원 이하, 선택 동의를 거부했다고 서비스 제공을 거부하면 3천만원 이하 과태료 대상입니다.",
      },
    },
    {
      id: "q3",
      group: "publish",
      weight: 3,
      title: "홈페이지 어디서나 개인정보처리방침을 볼 수 있어요",
      hint:
        "처리방침은 모든 페이지 하단(푸터)에서 항상 열 수 있어야 하고, 링크가 끊기거나 내용이 예전 상태로 남아 있으면 안 됩니다(개인정보 보호법 제30조).",
      options: [
        { key: "yes", label: "푸터에서 항상 볼 수 있어요", value: 1 },
        { key: "part", label: "있지만 찾기 어렵거나 오래됐어요", value: 0.5 },
        { key: "no", label: "아직 없어요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "처리방침 초안을 만들어 푸터의 '개인정보처리방침' 링크로 게시하세요.",
        steps: [
          "템플릿 탭에서 처리방침 초안을 생성해 내용을 확인합니다.",
          "사이트 모든 페이지 푸터에 같은 링크를 넣습니다.",
          "내용이 바뀌면 시행일과 변경 안내를 함께 갱신합니다.",
        ],
        template: "policy",
      },
      risk: {
        tag: "과태료",
        title: "처리방침 미수립·미공개",
        article: "개인정보 보호법 제30조, 제75조 제4항",
        penalty: "처리방침을 정하지 않거나 공개하지 않으면 1천만원 이하 과태료 대상입니다(과태료 부과기준 1회 200만원).",
      },
    },
    {
      id: "q4",
      group: "publish",
      weight: 2,
      title: "처리방침에 실제 받는 항목·보유기간·위탁사가 모두 적혀 있어요",
      hint:
        "처리방침에는 처리 목적, 항목, 보유 기간, 파기 방법, 제3자 제공, 위탁, 정보주체 권리, 보호책임자 연락처, 쿠키 사용 여부가 담겨야 합니다(법 제30조, 시행령 제31조).",
      options: [
        { key: "yes", label: "최신 상태로 모두 적혀 있어요", value: 1 },
        { key: "part", label: "일부 빠졌거나 예전 내용이에요", value: 0.5 },
        { key: "no", label: "거의 비어 있어요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "처리방침의 8가지 기본 항목을 실제 처리 내용과 맞춰 채우세요.",
        steps: [
          "수집 항목 표와 실제 입력 폼을 한 줄씩 대조합니다.",
          "위탁사가 추가·변경되면 위탁 표를 즉시 고칩니다.",
          "쿠키·분석 도구를 쓴다면 자동 수집 항목과 거부 방법을 적습니다.",
        ],
        template: "policy",
      },
      risk: {
        tag: "과태료",
        title: "처리방침 기재사항 누락",
        article: "개인정보 보호법 제30조, 시행령 제31조",
        penalty: "법정 기재사항이 빠지면 시정명령과 과태료 대상이 되고, 실제 처리와 다른 내용은 표시·광고 문제로 이어질 수 있습니다.",
      },
    },
    {
      id: "q5",
      group: "collect",
      weight: 3,
      title: "정보를 받기 전에 목적·항목·보유기간을 알려 주고 동의를 받아요",
      hint:
        "입력 폼 옆에 '무엇을, 왜, 언제까지'를 짧게라도 알리고 동의 체크를 받아야 합니다. 고지 없이 받은 정보는 나중에 이용 근거를 설명하기 어렵습니다(개인정보 보호법 제15조).",
      options: [
        { key: "yes", label: "폼마다 고지와 동의가 있어요", value: 1 },
        { key: "part", label: "고지만 있고 동의 체크는 없어요", value: 0.5 },
        { key: "no", label: "고지도 동의도 없어요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "입력 폼 바로 아래에 수집·이용 동의 문구를 넣으세요.",
        steps: [
          "필수 항목과 선택 항목을 구분해 표로 보여 줍니다.",
          "체크박스와 '자세히 보기' 링크(처리방침)를 함께 둡니다.",
          "문의 폼처럼 짧은 폼에는 한 줄 동의 문구로 충분합니다.",
        ],
        template: "consent",
      },
      risk: {
        tag: "과징금",
        title: "고지·동의 없는 수집",
        article: "개인정보 보호법 제15조, 제22조",
        penalty: "수집 근거가 없으면 시정명령·과징금 대상이고, 목적 밖 이용이나 동의 없는 제3자 제공은 5년 이하 징역 또는 5천만원 이하 벌금(법 제71조)까지 가능합니다.",
      },
    },
    {
      id: "q6",
      group: "publish",
      weight: 3,
      title: "결제·배송·문자 발송 업체를 처리방침에 밝히고 계약서를 써 뒀어요",
      hint:
        "카페24, 결제대행사, 문자 발송 업체에 주문자 정보를 넘겨 일을 대신하게 하면 '처리 위탁'입니다. 수탁자와 업무 내용을 공개하고 위탁 계약서를 문서로 남겨야 합니다(법 제26조).",
      options: [
        { key: "yes", label: "방침에 공개하고 계약서도 있어요", value: 1 },
        { key: "part", label: "공개는 했지만 계약서는 없어요", value: 0.5 },
        { key: "no", label: "공개도 계약도 안 했어요", value: 0 },
        { key: "na", label: "위탁하는 업체가 없어요", value: null },
      ],
      fix: {
        action: "방침의 위탁 표에 수탁자·업무를 적고, 업체와 위탁 계약서를 한 장이라도 남기세요.",
        steps: [
          "이용 중인 결제·배송·문자·호스팅 업체를 목록으로 정리합니다.",
          "처리방침 '개인정보 처리의 위탁' 표에 수탁자와 업무를 적습니다.",
          "수탁자와 개인정보 보호 의무, 재위탁 제한, 사고 책임을 담은 계약을 맺습니다.",
        ],
        template: "policy",
      },
      risk: {
        tag: "과태료",
        title: "위탁 계약·공개 의무 위반",
        article: "개인정보 보호법 제26조, 제75조 제3항·제4항",
        penalty: "위탁 시 문서로 계약하지 않거나 수탁자·업무 내용을 공개하지 않으면 각각 1천만원 이하 과태료 대상입니다.",
      },
    },
    {
      id: "q7",
      group: "store",
      weight: 2,
      title: "고객 정보를 다른 회사에 넘길 때는 따로 동의를 받아요",
      hint:
        "배송·결제는 위탁이지만, 광고·제휴·판매 목적으로 고객 명단을 넘기면 '제3자 제공'이라 목적·항목·보유기간을 알리고 별도 동의를 받아야 합니다(법 제17조).",
      options: [
        { key: "yes", label: "넘기지 않거나, 넘길 때 동의를 받아요", value: 1 },
        { key: "part", label: "넘긴 적은 있지만 동의는 없었어요", value: 0.5 },
        { key: "no", label: "구분 없이 넘기고 있어요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "제3자 제공이 있는지 목록으로 확인하고, 있다면 별도 동의를 받으세요.",
        steps: [
          "광고·제휴로 고객 정보를 넘기는 곳이 있는지 확인합니다.",
          "있다면 제공받는 자·목적·항목·보유기간을 표로 만들어 동의를 받습니다.",
          "위탁(업무 대행)과 제공(넘겨서 각자 이용)을 구분해 방침에 적습니다.",
        ],
        template: "consent",
      },
      risk: {
        tag: "형사",
        title: "동의 없는 제3자 제공",
        article: "개인정보 보호법 제17조, 제71조",
        penalty: "동의 없이 제3자에게 제공하면 5년 이하 징역 또는 5천만원 이하 벌금 대상입니다.",
      },
    },
    {
      id: "q8",
      group: "store",
      weight: 3,
      title: "보관 기간이 지난 정보는 바로 지우고, 지운 기록을 남겨요",
      hint:
        "탈퇴 회원 정보, 끝난 이벤트 응모 정보, 오래된 상담 기록은 지체 없이 파기해야 합니다. 전자상거래법상 보존 의무가 있는 기록은 따로 분리해 보관합니다(법 제21조).",
      options: [
        { key: "yes", label: "기간이 지나면 지우고 기록도 남겨요", value: 1 },
        { key: "part", label: "가끔 지우지만 기록은 없어요", value: 0.5 },
        { key: "no", label: "그대로 두고 있어요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "파기 기준일을 정하고, 지운 날짜와 대상를 간단히 기록하세요.",
        steps: [
          "항목별 보유 기간을 표로 정리합니다(예: 탈퇴 회원 즉시, 상담 1년).",
          "분기마다 한 번 파기하고, 파기 대장에 일시·대상·방법을 적습니다.",
          "법정 보존 기록은 별도 저장소로 옮겨 목적 외 이용을 막습니다.",
        ],
        template: "policy",
      },
      risk: {
        tag: "과태료",
        title: "보유 기간 경과 후 미파기",
        article: "개인정보 보호법 제21조, 제75조 제2항",
        penalty: "보유 기간이 지난 개인정보를 파기하지 않으면 3천만원 이하 과태료 대상이며, 유출 시 과징금 가중 요인이 됩니다.",
      },
    },
    {
      id: "q9",
      group: "access",
      weight: 2,
      title: "직원마다 계정을 따로 주고, 그만둔 사람 계정은 바로 정리해요",
      hint:
        "공용 아이디를 쓰거나 퇴사자 계정이 남아 있으면 유출 사고의 출발점이 됩니다. 누가 무엇을 열람했는지 남아야 책임 소재를 확인할 수 있습니다(안전성 확보조치 기준 제5조).",
      options: [
        { key: "yes", label: "사람별 계정, 퇴사 시 즉시 회수해요", value: 1 },
        { key: "part", label: "일부는 공용 계정이에요", value: 0.5 },
        { key: "no", label: "모두 같은 아이디를 써요", value: 0 },
        { key: "na", label: "혼자 일해서 해당 없어요", value: null },
      ],
      fix: {
        action: "관리자 계정을 사람별로 나누고 권한을 업무에 필요한 만큼만 주세요.",
        steps: [
          "쇼핑몰·호스팅 관리자 메뉴에서 계정을 개별 발급합니다.",
          "주문 조회만 필요한 사람에게는 수정·다운로드 권한을 빼세요.",
          "퇴사·업무 변경 시 그날 안에 권한을 회수하고 기록합니다.",
        ],
        template: null,
      },
      risk: {
        tag: "과태료",
        title: "접근 권한 관리 소홀",
        article: "개인정보 보호법 제29조, 안전성 확보조치 기준 제5조",
        penalty: "안전성 확보조치를 하지 않으면 3천만원 이하 과태료 대상이고, 유출 사고 시 책임이 커집니다.",
      },
    },
    {
      id: "q10",
      group: "access",
      weight: 3,
      title: "관리자 화면에 접속할 때 2단계 인증을 써요",
      hint:
        "2026년 10월 31일부터 외부에서 개인정보처리시스템에 접속하는 모든 사람에게 아이디·비밀번호 외 안전한 인증수단(OTP·인증서 등)이 요구됩니다. 쇼핑몰 관리자 페이지도 포함됩니다(안전성 확보조치 기준 제6조).",
      options: [
        { key: "yes", label: "OTP·인증서 등 2단계 인증을 써요", value: 1 },
        { key: "part", label: "일부 계정만 2단계 인증을 써요", value: 0.5 },
        { key: "no", label: "비밀번호 하나로만 접속해요", value: 0 },
        { key: "na", label: "관리자 화면이 없어요", value: null },
      ],
      fix: {
        action: "관리자 계정에 OTP(또는 인증서·보안토큰)를 붙이세요.",
        steps: [
          "호스팅·쇼핑몰·클라우드 콘솔의 2단계 인증 설정을 켭니다.",
          "관리자 권한이 있는 계정부터 우선 적용합니다.",
          "휴대폰을 잃어버렸을 때 복구할 수단도 함께 정합니다.",
        ],
        template: null,
      },
      risk: {
        tag: "과태료",
        title: "외부 접속 인증수단 미적용",
        article: "안전성 확보조치 기준 제6조 제2항, 개인정보 보호법 제29조",
        penalty: "아이디·비밀번호만으로 외부 접속을 허용하면 기준 미충족으로 3천만원 이하 과태료 대상이 될 수 있습니다.",
      },
    },
    {
      id: "q11",
      group: "access",
      weight: 3,
      title: "비밀번호는 되돌릴 수 없게, 주민번호·카드번호는 암호화해서 보관해요",
      hint:
        "비밀번호는 복호화되지 않는 일방향 암호화로 저장하고, 주민등록번호는 원칙적으로 수집할 수 없습니다. 카드 정보는 결제대행사에 맡기고 직접 저장하지 않는 것이 안전합니다(법 제24조의2, 안전성 기준 제7조).",
      options: [
        { key: "yes", label: "조치했고 주민번호는 받지 않아요", value: 1 },
        { key: "part", label: "암호화는 하지만 주민번호를 받아요", value: 0.5 },
        { key: "no", label: "잘 모르겠어요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "주민번호 입력 칸을 없애고, 비밀번호·고유식별정보를 암호화해 저장하세요.",
        steps: [
          "주민등록번호를 받는 폼과 저장 필드를 찾아 삭제합니다.",
          "비밀번호는 bcrypt·PBKDF2 등 일방향 해시로 저장합니다.",
          "카드 정보는 결제대행사에 맡기고 서버에 남기지 않습니다.",
        ],
        template: null,
      },
      risk: {
        tag: "형사",
        title: "고유식별정보 처리·암호화 위반",
        article: "개인정보 보호법 제24조의2, 제71조, 제75조",
        penalty: "주민등록번호 처리·암호화 의무 위반은 3천만원 이하 과태료(법 제75조 제2항 제7호·제8호)이고, 고유식별정보를 법적 근거 없이 처리한 경우에는 5년 이하 징역 또는 5천만원 이하 벌금(법 제71조 제5호)까지 가능합니다.",
      },
    },
    {
      id: "q12",
      group: "store",
      weight: 2,
      title: "유출 사고가 나면 누가 언제 어떻게 알릴지 정해 뒀어요",
      hint:
        "사고를 알게 되면 지체 없이 정보주체에게 알리고, 일정 규모 이상이면 개인정보위에 신고해야 합니다. 2026년 9월 개정으로 '유출 가능성' 단계의 통지도 도입됐습니다(법 제34조).",
      options: [
        { key: "yes", label: "담당자·연락처·신고 절차를 문서로 정해 뒀어요", value: 1 },
        { key: "part", label: "머릿속으로만 알고 있어요", value: 0.5 },
        { key: "no", label: "정해 둔 게 없어요", value: 0 },
        { key: "na", label: "해당 없어요", value: null },
      ],
      fix: {
        action: "한 장짜리 유출 대응 메모를 만들어 두세요.",
        steps: [
          "사고를 알게 된 즉시 할 일(차단, 비밀번호 변경, 백업 확인)을 적습니다.",
          "정보주체 통지 문구와 개인정보위 신고 연락처를 함께 둡니다.",
          "사고 대응 체계를 운영하면 과징금 감경 사유가 됩니다.",
        ],
        template: null,
      },
      risk: {
        tag: "과태료",
        title: "유출 통지·신고 절차 미비",
        article: "개인정보 보호법 제34조, 제75조 제2항",
        penalty: "유출 통지·신고 의무를 지키지 않으면 3천만원 이하 과태료 대상이고, 사전 대응 체계는 과징금 최대 40% 감경 사유입니다.",
      },
    },
  ];

  var GROUPS = [
    {
      id: "collect",
      label: "수집과 동의",
      desc: "받는 항목과 동의 방법",
      qids: ["q1", "q2", "q5"],
    },
    {
      id: "publish",
      label: "공개와 위탁",
      desc: "처리방침과 업체 관리",
      qids: ["q3", "q4", "q6"],
    },
    {
      id: "store",
      label: "제공과 파기",
      desc: "넘기는 정보와 보관 기간",
      qids: ["q7", "q8", "q12"],
    },
    {
      id: "access",
      label: "접근과 보안",
      desc: "계정, 인증, 암호화",
      qids: ["q9", "q10", "q11"],
    },
  ];

  var GRADES = [
    {
      min: 85,
      key: "safe",
      label: "안심",
      headline: "기본기는 갖춰져 있어요",
      desc: "지금 수준을 유지하면서, 6개월마다 한 번씩 다시 점검해 보세요.",
    },
    {
      min: 60,
      key: "watch",
      label: "보완 필요",
      headline: "몇 가지만 고치면 안정권이에요",
      desc: "우선 조치 3가지를 이번 주에 끝내면 대부분의 기본 의무를 채울 수 있어요.",
    },
    {
      min: 0,
      key: "risk",
      label: "위험",
      headline: "지금 바로 손봐야 할 항목이 있어요",
      desc: "동의·공개·파기처럼 확인이 쉬운 항목부터 정리하세요. 과태료로 이어지기 쉬운 부분입니다.",
    },
  ];

  /* ── 요금제 ──────────────────────────────────────────────────── */

  var PLANS = [
    {
      id: "free",
      name: "무료 자가진단",
      price: "0원",
      unit: "계속 무료",
      desc: "3분 진단과 문서 초안까지 직접 해보기",
      features: [
        "12문항 자가진단·안전 점수",
        "우선 조치 3가지와 법적 근거",
        "개인정보처리방침·동의서 초안 생성",
        "복사·인쇄·txt 저장",
      ],
      cta: "무료로 진단하기",
      highlight: false,
    },
    {
      id: "standard",
      name: "스탠다드",
      price: "월 19,000원",
      unit: "부가세 포함",
      desc: "바뀌는 법과 위탁사까지 계속 관리",
      features: [
        "무료 기능 전체",
        "법령·처리방침 변경 시 초안 자동 갱신",
        "월 1회 재점검 알림과 점수 변화 기록",
        "위탁사 목록 변경 체크리스트",
        "이메일 1:1 문의(영업일 48시간)",
      ],
      cta: "스탠다드 신청",
      highlight: true,
    },
    {
      id: "audit",
      name: "1회 정밀 점검",
      price: "건당 49,000원",
      unit: "1회 결제",
      desc: "전문가가 한 번 제대로 봐 주는 패키지",
      features: [
        "스탠다드 기능 1개월 포함",
        "전문가 검토 리포트(PDF)",
        "처리방침·내부관리계획 맞춤 수정",
        "30분 화상 피드백 1회",
      ],
      cta: "정밀 점검 신청",
      highlight: false,
    },
  ];

  var COMPARE = [
    { label: "3분 자가진단·점수", free: true, standard: true, audit: true },
    { label: "처리방침·동의서 초안", free: true, standard: true, audit: true },
    { label: "법령 변경 자동 반영", free: false, standard: true, audit: true },
    { label: "재점검 알림·점수 기록", free: false, standard: true, audit: true },
    { label: "전문가 검토 리포트", free: false, standard: false, audit: true },
    { label: "내부관리계획 맞춤 수정", free: false, standard: false, audit: true },
    { label: "화상 피드백", free: false, standard: false, audit: "30분" },
  ];

  var FAQ = [
    {
      q: "법률 자문을 받는 건가요?",
      a: "아니요. 이 서비스는 자가진단과 문서 초안을 제공하는 도구입니다. 초안은 일반적인 실무 기준으로 만들었고, 개별 사안의 최종 판단은 변호사나 개인정보보호 전문가의 검토가 필요합니다.",
    },
    {
      q: "진단 결과와 입력한 정보는 어디로 가나요?",
      a: "프로토타입에서는 모든 계산과 저장이 현재 브라우저 안에서만 이루어집니다. 서버로 전송되는 값은 없고, 새로고침해도 남는 것은 브라우저 저장소(localStorage)에만 있습니다.",
    },
    {
      q: "2026년 9월 개정법에서 무엇이 달라졌나요?",
      a: "반복적이거나 고의·중과실로 인한 대규모 유출에는 전체 매출액의 최대 10%까지 과징금을 부과할 수 있게 됐고, 개인정보 보호를 위해 미리 투자한 경우 최대 40% 감경됩니다. 대표자 책임과 개인정보 보호책임자(CPO)의 권한·책임도 강화됐습니다.",
    },
    {
      q: "소상공인도 ISMS-P 인증을 받아야 하나요?",
      a: "아닙니다. ISMS-P 인증 의무화는 2027년 7월 1일 시행 예정이며, 대상은 시행령에서 정한 주요 개인정보처리자로 한정됩니다. 다만 거래처·입찰 요건으로 요구받는 경우가 있어 미리 준비하는 곳도 있습니다.",
    },
    {
      q: "직원이 한 명도 없어도 점검할 게 있나요?",
      a: "있습니다. 혼자 운영해도 결제대행사·호스팅·문자 발송 업체에 정보를 위탁하고 있고, 관리자 계정 보안과 파기 기준은 그대로 적용됩니다.",
    },
  ];

  var LAWS = [
    {
      name: "개인정보 보호법",
      note: "2026. 9. 11. 시행",
      url: "https://www.law.go.kr/법령/개인정보보호법",
    },
    {
      name: "개인정보 보호법 시행령",
      note: "2026. 11. 10. 시행",
      url: "https://www.law.go.kr/법령/개인정보보호법시행령",
    },
    {
      name: "개인정보의 안전성 확보조치 기준",
      note: "2026. 10. 31. 확대 시행",
      url: "https://www.law.go.kr/LSW/admRulInfoR.do?admRulSeq=2100000281400",
    },
    {
      name: "개인정보 처리방침 작성지침",
      note: "개인정보보호위원회",
      url: "https://www.pipc.go.kr",
    },
  ];

  /* ── 문서 생성기 ─────────────────────────────────────────────── */

  var METHODS = {
    shop: "홈페이지 회원가입, 주문서 작성, 문의 게시판·이메일 상담, 전화 응대를 통해 수집합니다",
    saas: "회원가입, 서비스 내 계정 설정, 문의 채널·이메일 상담을 통해 수집합니다",
    booking: "예약 페이지, 전화·메신저 예약 접수, 방문 시 작성하는 서면을 통해 수집합니다",
    content: "구독 신청 폼, 이메일·메신저 문의를 통해 수집합니다",
  };

  var RETENTION_LABELS = {
    withdraw: "회원 탈퇴·서비스 이용 종료 시까지(이후 지체 없이 파기)",
    "1y": "마지막 이용일로부터 1년",
    "3y": "마지막 이용일로부터 3년",
  };

  function hasBatchim(word) {
    var text = (word || "").trim();
    if (!text) return false;
    var code = text.charCodeAt(text.length - 1);
    if (code < 0xac00 || code > 0xd7a3) return false;
    return (code - 0xac00) % 28 !== 0;
  }

  function josa(word, pair) {
    var parts = pair.split("/");
    return hasBatchim(word) ? parts[0] : parts[1];
  }

  function fullName(cfg) {
    return cfg.name || "회사";
  }

  function serviceLabel(cfg) {
    return cfg.service || cfg.name || "서비스";
  }

  function retentionFor(item, cfg) {
    if (item.id === "account") return "결제 승인 후 즉시 파기(카드 정보는 결제대행사가 보관)";
    if (item.kind === "order") {
      if (cfg.type === "booking") return "예약 완료 후 1년";
      return "5년(전자상거래법상 계약·결제 기록 보존)";
    }
    if (item.kind === "inquiry") return "처리 완료 후 1년";
    if (item.kind === "auto") return "3개월(통신비밀보호법상 접속 기록)";
    return RETENTION_LABELS[cfg.retention] || RETENTION_LABELS.withdraw;
  }

  function itemPurpose(item, typeId) {
    if (item.purposes && item.purposes[typeId]) return item.purposes[typeId];
    return item.purpose;
  }

  function collectItems(cfg) {
    var out = [];
    var catalog = (cfg.type === "shop" ? ["name", "phone", "address", "email", "order", "account", "inquiry"]
      : cfg.type === "saas" ? ["name", "email", "password", "phone", "company", "order", "log", "inquiry"]
      : cfg.type === "booking" ? ["name", "phone", "booking", "request", "inquiry"]
      : ["email", "name", "subscribe", "log"]);
    for (var i = 0; i < catalog.length; i += 1) {
      if (cfg.items.indexOf(catalog[i]) !== -1) {
        var item = itemById(catalog[i]);
        if (item) out.push(item);
      }
    }
    return out;
  }

  function collectVendors(cfg) {
    var out = [];
    for (var i = 0; i < cfg.vendors.length; i += 1) {
      var v = vendorById(cfg.vendors[i]);
      if (v) out.push(v);
    }
    return out;
  }

  function itemLines(cfg) {
    var items = collectItems(cfg);
    var lines = [];
    for (var i = 0; i < items.length; i += 1) {
      lines.push({
        label: items[i].label,
        purpose: itemPurpose(items[i], cfg.type),
        retention: retentionFor(items[i], cfg),
        required: items[i].required,
      });
    }
    return lines;
  }

  function buildPolicy(cfg) {
    var name = fullName(cfg);
    var service = serviceLabel(cfg);
    var items = itemLines(cfg);
    var vendors = collectVendors(cfg);
    var overseas = [];
    for (var i = 0; i < vendors.length; i += 1) if (vendors[i].overseas) overseas.push(vendors[i]);
    var officer = cfg.officer || "대표자";
    var email = cfg.email || "privacy@example.com";
    var phone = cfg.phone || "02-000-0000";
    var homepage = cfg.homepage || "홈페이지";
    var date = cfg.effectiveDate || "2026-12-07";

    var sections = [];

    sections.push({
      h: "1. 총칙",
      paras: [
        name + "(이하 \"회사\")" + josa(name, "은/는") + " 정보주체의 개인정보를 소중히 여기며, 「개인정보 보호법」 등 관련 법령을 준수하기 위하여 다음과 같이 개인정보처리방침을 수립·공개합니다.",
        "이 개인정보처리방침은 회사가 운영하는 " + service + "에 적용됩니다.",
      ],
    });

    sections.push({
      h: "2. 수집하는 개인정보 항목과 수집 방법",
      paras: [
        "회사는 서비스 제공에 필요한 최소한의 개인정보만 수집합니다. 수집 항목과 보유 기간은 다음과 같습니다.",
      ],
      table: {
        head: ["구분", "수집 항목", "수집 목적", "보유 기간"],
        widths: ["9%", "24%", "35%", "32%"],
        rows:
          items.length > 0
            ? items.map(function (item) {
                return [item.required ? "필수" : "선택", item.label, item.purpose, item.retention];
              })
            : [["-", "현재 수집하는 개인정보 항목이 없습니다.", "-", "-"]],
      },
      after: [
        "수집 방법: " + METHODS[cfg.type] + "." +
          (cfg.cookies
            ? " 서비스 이용 과정에서 접속 기록, 쿠키, 기기 정보가 자동으로 생성·수집될 수 있습니다."
            : ""),
      ],
    });

    var purposes = [];
    for (var p = 0; p < items.length; p += 1) {
      if (purposes.indexOf(items[p].purpose) === -1) purposes.push(items[p].purpose);
    }

    sections.push({
      h: "3. 개인정보의 처리 목적",
      paras: ["회사는 다음 목적 범위 안에서만 개인정보를 처리하며, 목적이 바뀌면 필요한 조치를 한 뒤 처리합니다."],
      bullets: purposes,
    });

    var retentionPara = [
      "회사는 수집 목적이 달성되거나 보유 기간이 지나면 지체 없이 해당 개인정보를 파기합니다.",
      "다만 관련 법령에 따라 보존이 필요한 기록은 아래 기간 동안 목적을 분리하여 보관합니다.",
    ];
    var retentionBullets;
    if (cfg.type === "booking") {
      retentionBullets = [
        "계약 또는 청약 철회 등에 관한 기록: 5년(전자상거래 등에서의 소비자보호에 관한 법률)",
        "대금 결제 및 재화·서비스 공급에 관한 기록: 5년(같은 법)",
        "소비자 불만 또는 분쟁 처리에 관한 기록: 3년(같은 법)",
        "웹사이트 접속에 관한 기록: 3개월(통신비밀보호법)",
      ];
    } else if (cfg.type === "content") {
      retentionBullets = [
        "구독 해지 기록: 5년(전자상거래법상 계약 기록)",
        "대금 결제 기록: 5년(전자상거래법)",
        "소비자 불만 또는 분쟁 처리 기록: 3년(전자상거래법)",
        "웹사이트 접속에 관한 기록: 3개월(통신비밀보호법)",
      ];
    } else {
      retentionBullets = [
        "계약 또는 청약 철회 등에 관한 기록: 5년(전자상거래 등에서의 소비자보호에 관한 법률)",
        "대금 결제 및 재화·서비스 공급에 관한 기록: 5년(같은 법)",
        "소비자 불만 또는 분쟁 처리에 관한 기록: 3년(같은 법)",
        "표시·광고에 관한 기록: 6개월(같은 법)",
        "웹사이트 접속에 관한 기록: 3개월(통신비밀보호법)",
      ];
    }

    sections.push({
      h: "4. 개인정보의 보유 및 이용 기간",
      paras: retentionPara,
      bullets: retentionBullets,
    });

    sections.push({
      h: "5. 개인정보의 제3자 제공",
      paras: [
        "회사는 정보주체의 개인정보를 처리 목적 범위 안에서만 이용하며, 원칙적으로 제3자에게 제공하지 않습니다.",
        "제3자 제공이 필요한 경우에는 제공받는 자, 제공 목적, 제공 항목, 보유 기간을 미리 알리고 별도 동의를 받습니다. 다만 법령에 따라 요구되는 경우에는 예외로 합니다.",
      ],
    });

    var vendorRows = vendors.map(function (v) {
      return [v.name, v.work, "위탁 계약 종료 시까지"];
    });

    sections.push({
      h: "6. 개인정보 처리의 위탁",
      paras: [
        "회사는 원활한 서비스 제공을 위하여 다음과 같이 개인정보 처리 업무를 위탁하고 있습니다.",
        "위탁 계약 시 개인정보 보호 관련 법령의 준수, 개인정보의 재위탁 제한, 안전성 확보조치, 사고 시 책임 등에 관한 사항을 문서에 명시하고 수탁자를 관리·감독합니다.",
      ],
      table:
        vendorRows.length > 0
          ? { head: ["수탁자", "위탁 업무", "보유 기간"], widths: ["32%", "46%", "22%"], rows: vendorRows }
          : { head: ["수탁자", "위탁 업무", "보유 기간"], widths: ["32%", "46%", "22%"], rows: [["해당 없음", "현재 위탁 중인 업체가 없습니다.", "-"]] },
    });

    if (overseas.length > 0) {
      sections.push({
        h: "7. 개인정보의 국외 이전",
        paras: [
          "회사는 서비스 운영을 위해 아래와 같이 개인정보를 국외로 이전하고 있습니다. 국외 이전을 원하지 않으시면 서비스 이용을 중단하거나 동의를 철회할 수 있으며, 이 경우 일부 서비스 이용이 제한될 수 있습니다.",
        ],
        table: {
          head: ["이전받는 자", "국가", "이전 항목", "이전 목적"],
          widths: ["30%", "12%", "26%", "32%"],
          rows: overseas.map(function (v) {
            return [v.name, v.country || "미국", "서비스 이용에 필요한 개인정보", v.work];
          }),
        },
        after: [
          "이전 방법: 정보통신망을 통한 전송(전송 시 암호화). 이전 일시와 방법은 서비스 이용 시점입니다.",
        ],
      });
    }

    sections.push({
      h: (overseas.length > 0 ? "8" : "7") + ". 개인정보의 파기 절차 및 방법",
      paras: [
        "회사는 파기 사유가 발생한 개인정보를 내부 절차에 따라 지체 없이 파기합니다.",
        "전자적 파일 형태는 복구할 수 없는 방법으로 삭제하고, 종이 문서는 분쇄하거나 소각합니다.",
        "법령에 따라 보존해야 하는 정보는 별도의 저장 공간에 분리 보관하며, 보존 목적 외로는 이용하지 않습니다.",
      ],
    });

    var nextNo = overseas.length > 0 ? 9 : 8;

    sections.push({
      h: nextNo + ". 정보주체와 법정대리인의 권리·의무 및 행사 방법",
      paras: [
        "정보주체는 언제든지 개인정보 열람, 정정·삭제, 처리 정지를 요구할 수 있습니다.",
        "요구는 서면, 전화, 이메일(" + email + ")로 하실 수 있으며, 회사는 관련 법령에서 정한 기간(10일) 이내에 조치합니다.",
        "만 14세 미만 아동의 개인정보를 처리하는 경우에는 법정대리인의 동의를 받고, 법정대리인이 권리를 대신 행사할 수 있습니다.",
      ],
    });

    sections.push({
      h: nextNo + 1 + ". 개인정보의 안전성 확보조치",
      paras: ["회사는 개인정보의 안전한 처리를 위해 다음과 같은 조치를 하고 있습니다."],
      bullets: [
        "관리적 조치: 내부 관리계획 수립, 개인정보 취급자 최소화 및 정기 교육, 접근 권한의 차등 부여",
        "기술적 조치: 비밀번호 일방향 암호화, 고유식별정보·민감정보 암호화, 보안 프로그램 운영, 접속 기록의 보관 및 점검",
        "기술적 조치: 관리자 계정의 2단계 인증, 일정 횟수 이상 인증 실패 시 접근 제한, 장기간 미사용 계정 차단",
        "물리적 조치: 서버·문서 보관 장소의 출입 통제",
      ],
    });

    if (cfg.cookies) {
      sections.push({
        h: nextNo + 2 + ". 개인정보 자동 수집 장치의 설치·운영 및 거부",
        paras: [
          "회사는 이용자에게 맞춤형 서비스를 제공하기 위해 쿠키(cookie)를 사용합니다.",
          "이용자는 웹브라우저 설정에서 쿠키 저장을 허용·차단할 수 있습니다. 다만 쿠키를 차단하면 로그인 유지 등 일부 서비스 이용이 제한될 수 있습니다.",
          "자동으로 수집되는 정보: 접속 IP, 브라우저 종류, 방문 일시, 서비스 이용 기록",
        ],
      });
    }

    var lastNo = cfg.cookies ? nextNo + 3 : nextNo + 2;

    sections.push({
      h: lastNo + ". 개인정보 보호책임자 및 고충처리",
      paras: ["회사는 개인정보 처리에 관한 업무를 총괄하고 정보주체의 불만을 처리하기 위해 아래와 같이 개인정보 보호책임자를 지정하고 있습니다."],
      table: {
        head: ["구분", "내용"],
        widths: ["32%", "68%"],
        rows: [
          ["개인정보 보호책임자", officer],
          ["연락처", phone + " / " + email],
          ["처리 부서", service + " 고객지원"],
        ],
      },
      after: [
        "정보주체는 개인정보 보호와 관련한 문의·불만·피해 구제를 위 연락처로 요청할 수 있으며, 회사는 지체 없이 답변하고 처리합니다.",
        "추가로 개인정보 분쟁조정위원회(1833-6972), 개인정보침해 신고센터(118), 대검찰청(1301), 경찰청(182)에 도움을 요청할 수 있습니다.",
      ],
    });

    sections.push({
      h: lastNo + 1 + ". 개인정보 처리방침의 변경",
      paras: [
        "이 개인정보 처리방침은 시행일부터 적용됩니다.",
        "내용이 추가·삭제·수정되는 경우 시행 7일 전부터 " + homepage + "를 통해 알립니다. 다만 정보주체의 권리에 중대한 변경이 있는 경우에는 30일 전에 알립니다.",
      ],
    });

    sections.push({
      h: lastNo + 2 + ". 시행일",
      paras: ["이 개인정보처리방침은 " + date + "부터 시행합니다."],
    });

    sections.forEach(function (section, idx) {
      section.h = idx + 1 + ". " + section.h.replace(/^\d+\.\s*/, "");
    });

    return {
      title: "개인정보처리방침",
      meta: name + " · 시행일 " + date,
      sections: sections,
      notice: "이 초안은 일반적인 실무 기준으로 만든 예시이며 법률 자문이 아닙니다. 실제 게시 전 실제 처리 내용과 대조하고 전문가 검토를 권장합니다.",
    };
  }

  function buildConsent(cfg) {
    var name = fullName(cfg);
    var items = collectItems(cfg);
    var vendors = collectVendors(cfg);
    var email = cfg.email || "privacy@example.com";
    var date = cfg.effectiveDate || "2026-12-07";
    var requiredRows = [];
    var optionalRows = [];
    for (var i = 0; i < items.length; i += 1) {
      var row = [items[i].label, itemPurpose(items[i], cfg.type), retentionFor(items[i], cfg)];
      if (items[i].required) requiredRows.push(row);
      else optionalRows.push(row);
    }

    var sections = [];

    sections.push({
      h: "1. 수집·이용 안내",
      paras: [
        name + josa(name, "은/는") + " 아래와 같이 개인정보를 수집·이용하고자 합니다. 내용을 확인하신 후 동의 여부를 결정해 주세요.",
        "필수 항목에 동의하지 않으실 수 있으나, 이 경우 서비스 이용이 제한됩니다. 선택 항목에 동의하지 않아도 서비스는 정상적으로 이용하실 수 있습니다.",
      ],
    });

    sections.push({
      h: "2. 필수 수집 항목",
      paras: [],
      table: {
        head: ["수집 항목", "이용 목적", "보유 기간"],
        widths: ["30%", "40%", "30%"],
        rows: requiredRows.length > 0 ? requiredRows : [["-", "필수 수집 항목이 없습니다.", "-"]],
      },
    });

    if (optionalRows.length > 0) {
      sections.push({
        h: "3. 선택 수집 항목",
        paras: ["선택 항목은 동의하지 않아도 서비스 이용에 제한이 없습니다."],
        table: { head: ["수집 항목", "이용 목적", "보유 기간"], widths: ["30%", "40%", "30%"], rows: optionalRows },
      });
    }

    if (cfg.marketing) {
      sections.push({
        h: (optionalRows.length > 0 ? "4" : "3") + ". 마케팅 정보 수신 동의(선택)",
        paras: [
          "회사는 아래 목적으로 개인정보를 이용하여 광고성 정보를 보낼 수 있습니다.",
        ],
        bullets: [
          "이용 목적: 이벤트·할인·새 소식 안내",
          "전송 수단: 이메일, 문자메시지, 카카오 알림톡",
          "보유 기간: 동의 철회 또는 회원 탈퇴 시까지",
          "광고성 정보는 제목에 (광고)를 표시하고, 언제든 수신 거부할 수 있습니다.",
        ],
      });
    }

    sections.push({
      h: "5. 동의 내용",
      paras: ["위 내용을 확인하였으며, 다음과 같이 동의합니다."],
      checkboxes: [
        "필수 개인정보 수집·이용에 동의합니다.",
        cfg.marketing ? "선택: 마케팅 목적 개인정보 이용 및 광고성 정보 수신에 동의합니다." : "",
        "개인정보 처리방침을 확인하였습니다.",
      ].filter(Boolean),
    });

    if (vendors.length > 0) {
      sections.push({
        h: "6. 처리 위탁 안내",
        paras: [
          "서비스 제공을 위해 아래 업체에 개인정보 처리 업무를 위탁하고 있으며, 자세한 내용은 개인정보처리방침에서 확인하실 수 있습니다.",
        ],
        inline: vendors.map(function (v) {
          return v.name + "(" + v.work + ")";
        }),
      });
    }

    sections.push({
      h: "7. 문의 폼용 짧은 동의 문구",
      paras: [
        "문의 접수 및 답변을 위해 이름, 이메일, 문의 내용을 수집·이용합니다. 보유 기간은 답변 완료 후 1년이며, 동의를 거부하실 경우 문의 접수가 제한됩니다.",
      ],
      checkboxes: ["위 내용에 동의합니다."],
    });

    sections.push({
      h: "8. 안내 사항",
      paras: [
        "만 14세 미만 아동의 개인정보를 처리하는 경우에는 법정대리인의 동의를 받아야 합니다.",
        "동의를 받은 날짜와 동의 내용을 함께 보관해 주세요. 나중에 동의 사실을 확인하는 자료가 됩니다.",
        "문의: " + email,
      ],
    });

    sections.push({
      h: "9. 서명",
      paras: ["작성일: " + date, "성명: ______________________  (서명 또는 인)"],
    });

    sections.forEach(function (section, idx) {
      section.h = idx + 1 + ". " + section.h.replace(/^\d+\.\s*/, "");
    });

    return {
      title: "개인정보 수집·이용 동의서",
      meta: name + " · " + date,
      sections: sections,
      notice: "이 초안은 일반적인 실무 기준으로 만든 예시이며 법률 자문이 아닙니다. 실제 사용 전 수집 항목과 보유 기간을 확인하세요.",
    };
  }

  function documentToText(doc) {
    var lines = [];
    lines.push(doc.title);
    if (doc.meta) lines.push(doc.meta);
    lines.push("");
    for (var i = 0; i < doc.sections.length; i += 1) {
      var s = doc.sections[i];
      lines.push(s.h);
      if (s.paras) for (var p = 0; p < s.paras.length; p += 1) if (s.paras[p]) lines.push(s.paras[p]);
      if (s.bullets) for (var b = 0; b < s.bullets.length; b += 1) lines.push("· " + s.bullets[b]);
      if (s.inline) lines.push("· " + s.inline.join(", "));
      if (s.table) {
        lines.push("");
        lines.push(s.table.head.join(" | "));
        for (var r = 0; r < s.table.rows.length; r += 1) lines.push(s.table.rows[r].join(" | "));
      }
      if (s.checkboxes) for (var c = 0; c < s.checkboxes.length; c += 1) lines.push("□ " + s.checkboxes[c]);
      if (s.after) for (var a = 0; a < s.after.length; a += 1) lines.push(s.after[a]);
      lines.push("");
    }
    if (doc.notice) {
      lines.push("[안내] " + doc.notice);
      lines.push("");
    }
    lines.push("문서 기준일 " + META.updated + " · " + META.name);
    return lines.join("\n");
  }

  window.PC_DATA = {
    META: META,
    TYPES: TYPES,
    ITEMS: ITEMS,
    VENDORS: VENDORS,
    QUESTIONS: QUESTIONS,
    GROUPS: GROUPS,
    GRADES: GRADES,
    PLANS: PLANS,
    COMPARE: COMPARE,
    FAQ: FAQ,
    LAWS: LAWS,
    RETENTION_LABELS: RETENTION_LABELS,
    itemById: itemById,
    vendorById: vendorById,
    buildPolicy: buildPolicy,
    buildConsent: buildConsent,
    documentToText: documentToText,
    retentionFor: retentionFor,
    collectItems: collectItems,
    collectVendors: collectVendors,
  };
})();
