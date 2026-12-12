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
    email: 'skysong90@gmail.com',                    // e.g. 'hello@yourdomain.com'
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
      script: '//t1.daumcdn.net/kas/static/ba.min.js'
    }
  },

  /* ----- affiliate / gear banner ------------------------------------------ */
  /* Replace each url with your own tracked link (Coupang Partners / Amazon
     Associates). Until then they point at a plain retailer search, which is
     honest and still useful to a reader. */
  affiliates: {
    enabled: true,
    disclosure: {
      ko: '제휴 링크입니다. 구매하시면 사이트 운영에 도움이 됩니다.',
      en: 'Affiliate links. Purchases help keep the site running.'
    },
    items: [
      {
        id: 'mic',
        title: { ko: 'USB 콘덴서 마이크', en: 'USB condenser mic' },
        desc:  { ko: '쇼츠 내레이션의 8할은 목소리. 노이즈 캔슬링이 있는 모델이 무난합니다.',
                 en: 'Most of a Short is the voice. Pick a model with decent noise rejection.' },
        cta:   { ko: '가격 보기', en: 'Check price' },
        url: 'https://search.shopping.naver.com/search/all?query=usb%20%EC%BD%98%EB%8D%B4%EC%84%9C%20%EB%A7%88%EC%9D%B4%ED%81%AC'
      },
      {
        id: 'light',
        title: { ko: 'LED 링라이트', en: 'LED ring light' },
        desc:  { ko: '얼굴이 어두우면 썸네일에서 눈이 사라집니다. 45cm 이상을 권합니다.',
                 en: 'A dark face loses its eyes in a thumbnail. 18-inch or larger.' },
        cta:   { ko: '가격 보기', en: 'Check price' },
        url: 'https://search.shopping.naver.com/search/all?query=led%20%EB%A7%81%EB%9D%BC%EC%9D%B4%ED%8A%B8'
      },
      {
        id: 'tripod',
        title: { ko: '스마트폰 삼각대', en: 'Phone tripod' },
        desc:  { ko: '쇼츠는 흔들림만 잡아도 시청 지속이 달라집니다.',
                 en: 'Killing the shake alone changes how long people stay.' },
        cta:   { ko: '가격 보기', en: 'Check price' },
        url: 'https://search.shopping.naver.com/search/all?query=%EC%8A%A4%EB%A7%88%ED%8A%B8%ED%8F%B0%20%EC%82%BC%EA%B0%81%EB%8C%80'
      },
      {
        id: 'edit',
        title: { ko: '영상 편집 입문서', en: 'Editing starter guide' },
        desc:  { ko: '컷 리듬과 자막 타이밍을 한 번에 잡는 기본서.',
                 en: 'Cut rhythm and caption timing in one pass.' },
        cta:   { ko: '살펴보기', en: 'Browse' },
        url: 'https://search.shopping.naver.com/search/all?query=%EC%98%81%EC%83%81%20%ED%8E%B8%EC%A7%91%20%EC%9E%85%EB%AC%B8'
      }
    ]
  },

  /* ----- analytics (optional) --------------------------------------------- */
  analytics: {
    enabled: false,
    ga4: ''                                           // 'G-XXXXXXXXXX'
  }
};
