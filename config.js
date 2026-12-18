/* =============================================================================
 * HookCraft — site configuration
 * -----------------------------------------------------------------------------
 * Everything you need to change for launch lives in this one file.
 * Edit, save, deploy. No build step.
 * ========================================================================== */
window.HC_CONFIG = {

  /* ----- identity ---------------------------------------------------------- */
  siteName: 'HookCraft',
  /* Used for canonical URLs inside the app (the static pages carry their own). */
  siteUrl: 'https://hibil202.github.io/creator-toolkit',

  /* Where "contact us" points. GitHub Issues is the default because it is real,
     public and needs no mailbox. Put an address in `email` only if you are happy
     to publish it: AdSense review looks for a reachable contact channel. */
  contact: {
    email: 'skyapps.help@gmail.com',                    // e.g. 'hello@yourdomain.com'
    github: 'https://github.com/Hibil202/creator-toolkit/issues'
  },

  /* ----- advertising ------------------------------------------------------- */
  /* `enabled: false` renders nothing at all (no empty boxes, no layout shift).
     Turn it on only after the ad account is approved. */
  ads: {
    enabled: false,
    provider: 'adsense',                              // 'adsense' | 'adfit'
    adsense: {
      client: 'ca-pub-6357760379773666',              // your AdSense publisher ID
      slots: {
        top:    '',                                   // data-ad-slot values
        mid:    '',
        bottom: ''
      }
    },
    adfit: {
      unit: '',                                       // Kakao AdFit unit id
      script: 'https://t1.daumcdn.net/kas/static/ba.min.js'
    }
  },

  /* ----- affiliate / gear banner ------------------------------------------ */
  /* Each url is a Coupang Partners tracked short link. If you swap a product,
     replace its url with a new one generated in partners.coupang.com (채널 아이디 webapp01).
     기존 링크는 뒤에 ?subId=webapp01 을 붙여 웹앱 유입을 구분합니다. */
  affiliates: {
    enabled: true,
    disclosure: {
      ko: '이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.',
      en: 'Affiliate links (Coupang Partners). We may earn a small commission when you buy through them.'
    },
    items: [
      {
        id: 'mic',
        title: { ko: 'USB 콘덴서 마이크', en: 'USB condenser mic' },
        desc:  { ko: '쇼츠 내레이션의 8할은 목소리. 노이즈 캔슬링이 있는 모델이 무난합니다.',
                 en: 'Most of a Short is the voice. Pick a model with decent noise rejection.' },
        cta:   { ko: '가격 보기', en: 'Check price' },
        url: 'https://link.coupang.com/a/jpYwimHhWm?subId=webapp01'
      },
      {
        id: 'light',
        title: { ko: 'LED 링라이트', en: 'LED ring light' },
        desc:  { ko: '얼굴이 어두우면 썸네일에서 눈이 사라집니다. 45cm 이상을 권합니다.',
                 en: 'A dark face loses its eyes in a thumbnail. 18-inch or larger.' },
        cta:   { ko: '가격 보기', en: 'Check price' },
        url: 'https://link.coupang.com/a/jpYzs5ElzM?subId=webapp01'
      },
      {
        id: 'tripod',
        title: { ko: '스마트폰 삼각대', en: 'Phone tripod' },
        desc:  { ko: '쇼츠는 흔들림만 잡아도 시청 지속이 달라집니다.',
                 en: 'Killing the shake alone changes how long people stay.' },
        cta:   { ko: '가격 보기', en: 'Check price' },
        url: 'https://link.coupang.com/a/jpYA2CxQFo?subId=webapp01'
      },
      {
        id: 'edit',
        title: { ko: '영상 편집 입문서', en: 'Editing starter guide' },
        desc:  { ko: '컷 리듬과 자막 타이밍을 한 번에 잡는 기본서.',
                 en: 'Cut rhythm and caption timing in one pass.' },
        cta:   { ko: '살펴보기', en: 'Browse' },
        url: 'https://link.coupang.com/a/jpYCCubk6u?subId=webapp01'
      }
    ]
  },

  /* ----- analytics (optional) --------------------------------------------- */
  analytics: {
    enabled: true,
    ga4: 'G-KHGJPR4GH3'                                 // 태그는 각 페이지 <head>에 고정 삽입
  }
};
