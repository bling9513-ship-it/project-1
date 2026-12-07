/* 사기방패 — 예시 문자와 챌린지 문제 데이터
   모든 문자는 학습·시연용으로 만든 가상의 예시이며 실제 발신자와 무관합니다. */

window.SHIELD_DATA = (function () {
  "use strict";

  var samples = [
    {
      id: "delivery",
      label: "택배 사칭",
      text:
        "[CJ대한통운] 고객님의 상품이 주소 불일치로 반송 예정입니다.\n" +
        "12월 8일 오전까지 배송 정보를 확인해 주세요.\n" +
        "▶ http://cjlogistics-delivery.top/check"
    },
    {
      id: "agency",
      label: "기관 사칭",
      text:
        "[금융감독원] 귀하의 계좌가 이상 거래로 정지되었습니다.\n" +
        "본인 확인 후 24시간 이내에 해제할 수 있습니다.\n" +
        "인증번호 6자리를 입력해 주세요.\n" +
        "▶ http://fss-safe.xyz/verify"
    },
    {
      id: "obituary",
      label: "부고·청첩장",
      text:
        "[부고] 故 김영수님께서 별세하셨습니다.\n" +
        "조문 일정과 장례식장 안내를 확인해 주세요.\n" +
        "▶ https://me2.do/x8Kd2Q"
    },
    {
      id: "normal",
      label: "정상 문자",
      text: "내일 3시 미팅 장소는 강남역 2번 출구 근처로 바꿨어요.\n늦으면 연락드릴게요."
    }
  ];

  var questions = [
    {
      id: "q01",
      tag: "택배",
      avatar: "CJ",
      sender: "CJ대한통운",
      time: "오후 2:14",
      body:
        "[CJ대한통운] 고객님의 상품이 주소 불일치로 반송 예정입니다.\n" +
        "오늘 안에 배송 정보를 확인하지 않으면 발송인에게 반송됩니다.",
      link: "http://cjlogistics-delivery.top/check",
      isScam: true,
      reason:
        "CJ대한통운 공식 주소(cjlogistics.co.kr)가 아닌 비슷한 이름의 도메인이고, http로 연결돼요. 택배사는 문자 링크로 주소를 다시 입력하게 하지 않습니다."
    },
    {
      id: "q02",
      tag: "지인",
      avatar: "민",
      sender: "010-2847-1930",
      time: "오후 6:02",
      body: "민지야 나 지하철 탔어. 3번 출구에서 만나자.",
      link: "",
      isScam: false,
      reason:
        "링크도, 돈이나 개인정보 요구도 없어요. 아는 사람과의 짧은 약속 문자는 흔한 정상 패턴입니다."
    },
    {
      id: "q03",
      tag: "금융",
      avatar: "KB",
      sender: "국민은행",
      time: "오전 10:31",
      body:
        "[KB국민은행] 본인확인 서비스 신청이 접수되었습니다.\n" +
        "본인이 신청하지 않았다면 아래에서 즉시 취소해 주세요.",
      link: "https://kb-star.xyz/cancel",
      isScam: true,
      reason:
        "국민은행 공식 도메인은 kbstar.com이에요. 하이픈을 넣은 kb-star.xyz는 유사 도메인이며, '즉시 취소'라는 압박으로 클릭을 유도합니다."
    },
    {
      id: "q04",
      tag: "기관",
      avatar: "검",
      sender: "02-1234-5678",
      time: "오전 9:12",
      body:
        "서울중앙지검 수사과입니다.\n" +
        "귀하의 계좌가 범죄에 연루되어 확인이 필요합니다.\n" +
        "담당 수사관 010-2871-0042로 연락 주세요.",
      link: "",
      isScam: true,
      reason:
        "수사기관은 문자로 개인 휴대폰 번호를 주며 연락하라고 하지 않아요. 계좌 연루·수사라는 말로 겁을 주는 대표적인 기관 사칭입니다."
    },
    {
      id: "q05",
      tag: "결제",
      avatar: "카",
      sender: "카카오페이",
      time: "오후 8:40",
      body:
        "[카카오페이] 12월 5일 결제 8,400원이 정상 승인되었습니다.\n" +
        "승인 내역은 카카오페이 앱에서 확인하실 수 있습니다.",
      link: "",
      isScam: false,
      reason:
        "외부 링크 없이 자사 앱에서 확인하라고 안내해요. 금액이 적혀 있어도 송금·인증번호를 요구하지 않으면 정상 결제 안내일 수 있습니다."
    },
    {
      id: "q06",
      tag: "부고",
      avatar: "부",
      sender: "010-3921-7788",
      time: "오전 7:44",
      body:
        "[부고] 故 김영수님께서 별세하셨습니다.\n" +
        "조문 일정과 장례식장 위치를 확인해 주세요.",
      link: "https://me2.do/x8Kd2Q",
      isScam: true,
      reason:
        "부고·청첩장에 단축 URL을 붙이는 방식은 대표적인 스미싱이에요. 실제 부고는 보통 가족이나 지인이 직접 알리고, 링크로 조문 일정을 보내지 않습니다."
    },
    {
      id: "q07",
      tag: "정부",
      avatar: "정",
      sender: "정부24",
      time: "오후 1:20",
      body:
        "[정부24] 신청하신 주민등록등본 발급이 완료되었습니다.\n" +
        "발급 문서는 정부24 앱에서 확인하실 수 있습니다.",
      link: "",
      isScam: false,
      reason:
        "발급 완료를 알리고 앱에서 확인하라고 안내하는 정상 형태예요. 링크를 눌러 로그인하라는 요구가 없습니다."
    },
    {
      id: "q08",
      tag: "건강보험",
      avatar: "건",
      sender: "국민건강보험",
      time: "오후 5:03",
      body:
        "[국민건강보험] 미납 보험료 89,000원이 확인되었습니다.\n" +
        "오늘까지 납부하지 않으면 연체료가 부과됩니다.",
      link: "https://nhis-pay.click",
      isScam: true,
      reason:
        "건강보험공단은 문자 링크로 결제를 요구하지 않아요. .click 도메인과 '오늘까지'라는 압박, 납부 유도가 함께 나타났습니다."
    },
    {
      id: "q09",
      tag: "지인 사칭",
      avatar: "엄",
      sender: "010-5012-3344",
      time: "오후 11:18",
      body:
        "엄마 나야. 폰 액정이 깨져서 이 번호로 연락해.\n" +
        "급하게 돈을 보내야 하는데 340-1234-5678로 50만원만 보내줄 수 있어?",
      link: "",
      isScam: true,
      reason:
        "새 번호로 연락하며 급하게 송금을 요청하는 것은 메신저 피싱의 전형이에요. 반드시 원래 번호로 직접 전화해 확인해야 합니다."
    },
    {
      id: "q10",
      tag: "공공",
      avatar: "우",
      sender: "우체국",
      time: "오전 11:05",
      body:
        "[우체국] 등기 우편물 배송 조회 안내입니다.\n" +
        "운송장 번호는 1234-5678-9012이며, 아래 링크에서 조회할 수 있습니다.",
      link: "https://www.koreapost.go.kr/track",
      isScam: false,
      reason:
        "koreapost.go.kr은 우체국 공식 도메인이에요. 공식 도메인으로 연결되고 개인정보나 송금을 요구하지 않으면 정상 안내로 볼 수 있습니다."
    }
  ];

  return {
    samples: samples,
    challenge: {
      timeLimit: 60,
      questions: questions
    }
  };
})();
