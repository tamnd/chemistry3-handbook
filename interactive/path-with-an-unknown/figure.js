/* O1, chapter 14: six meetings on the path with five gates. The formulas come from structures/ and are turned into SVG by a program: [width, drawing]. */
chbFigure("path-with-an-unknown", (function () {
  var W = 420, H = 238, SHUT = [0, 4, 0, 0, 0, 3], INKS = ["#0F6868", "#B45309", "#1D4ED8", "#BE123C", "#86198F"];
  // The molecule, its partner and what comes out, or 0 for nothing.
  var MEET = [
    [[133.1, '<path class="line" style="stroke-width:1" d="M114.7 3.1L97.7 -6.7M97.7 -6.7L74.7 6.7M74.7 6.7L51.6 -6.7M51.6 -6.7L28.5 6.7M28.5 6.7L13.1 -2.3"/><text x="120.8" y="11.1" text-anchor="middle" font-size="12.5" fill="#C30503">O</text><text x="129" y="11.1" text-anchor="middle" font-size="12.5" fill="#C30503">H</text><text x="5.5" y="-2.3" text-anchor="middle" font-size="12.5" fill="#691310">Br</text>'], [19.7, '<text x="12.6" y="6.1" text-anchor="middle" font-size="12.5" fill="#C30503">O</text><text x="4.2" y="6.1" text-anchor="middle" font-size="12.5" fill="#C30503">H</text><text x="19.7" y="-1.1" text-anchor="middle" font-size="12.5" fill="#C30503">−</text>'], [45, '<path class="line" style="stroke-width:1" d="M45 0L29.3 -21.6M29.3 -21.6L4 -13.3M4 -13.3L4 7.4M10.1 15.3L29.3 21.6M29.3 21.6L45 0"/><text x="4" y="17.7" text-anchor="middle" font-size="12.5" fill="#C30503">O</text>']],
    [[74.7, '<path class="line" style="stroke-width:1" d="M9.8 -23.1L23.1 0M23.1 0L36.4 23.1M23.1 0L0 13.3M23.1 0L46.1 -13.3M46.1 -13.3L61.6 -4.4"/><text x="69.2" y="4.4" text-anchor="middle" font-size="12.5" fill="#691310">Br</text>'], [53.3, '<path class="line" style="stroke-width:1" d="M0 4.8L23.1 -8.5M23.1 -8.5L40 1.2"/><text x="46.1" y="9.2" text-anchor="middle" font-size="12.5" fill="#C30503">O</text><text x="53.3" y="2.0" text-anchor="middle" font-size="12.5" fill="#C30503">−</text>'], 0],
    [[51.6, '<path class="line" style="stroke-width:1" d="M0 4.8L23.1 -8.5M23.1 -8.5L38.5 0.4"/><text x="46.1" y="9.2" text-anchor="middle" font-size="12.5" fill="#691310">Br</text>'], [52.8, '<path class="line" style="stroke-width:1" d="M0 4.8L23.1 -8.5M23.1 -8.5L41.2 2"/><text x="46.1" y="9.2" text-anchor="middle" font-size="12.5" fill="#81763A">S</text><text x="52.8" y="2.6" text-anchor="middle" font-size="12.5" fill="#81763A">−</text>'], [92.3, '<path class="line" style="stroke-width:1" d="M0 4.8L23.1 -8.5M23.1 -8.5L41.2 2M51.1 2L69.2 -8.5M69.2 -8.5L92.3 4.8"/><text x="46.1" y="9.2" text-anchor="middle" font-size="12.5" fill="#81763A">S</text>']],
    [[46.1, '<path class="line" style="stroke-width:1" d="M0 5.4L23.1 -7.9M23.1 -7.9L46.1 5.4M23.2 -2.6L41.4 7.9"/>'], [19.5, '<text x="14" y="4.4" text-anchor="middle" font-size="12.5" fill="#691310">Br</text><text x="4.2" y="4.4" text-anchor="middle" font-size="12.5" fill="#691310">H</text>'], [46.1, '<path class="line" style="stroke-width:1" d="M0 21.9L23.1 8.5M23.1 8.5L46.1 21.9M23.1 8.5L23.1 -12.2"/><text x="23.1" y="-13.7" text-anchor="middle" font-size="12.5" fill="#691310">Br</text>']],
    [[46.1, '<path class="line" style="stroke-width:1" d="M0 21.9L23.1 8.5M23.1 8.5L46.1 21.9M23.1 8.5L23.1 -12.2"/><text x="23.1" y="-13.7" text-anchor="middle" font-size="12.5" fill="#691310">Br</text>'], [53.3, '<path class="line" style="stroke-width:1" d="M0 4.8L23.1 -8.5M23.1 -8.5L40 1.2"/><text x="46.1" y="9.2" text-anchor="middle" font-size="12.5" fill="#C30503">O</text><text x="53.3" y="2.0" text-anchor="middle" font-size="12.5" fill="#C30503">−</text>'], [46.1, '<path class="line" style="stroke-width:1" d="M0 5.4L23.1 -7.9M23.1 -7.9L46.1 5.4M23.2 -2.6L41.4 7.9"/>']],
    [[19.8, '<text x="3.7" y="3.0" text-anchor="middle" font-size="12.5" fill="#43474D">C</text><text x="13.6" y="3.0" text-anchor="middle" font-size="12.5" fill="#43474D">H₄</text>'], [20.7, '<text x="16.7" y="3.0" text-anchor="middle" font-size="12.5" fill="#C30503">O</text><text x="6.2" y="3.0" text-anchor="middle" font-size="12.5" fill="#C30503">H₂</text>'], 0]
  ];
  var ASK = { en: [["which pairs", "are rich?"], ["where can", "a pair go?"], ["what is", "left behind?"], ["can the two", "ends meet?"], ["which pass", "is lowest?"]],
    vi: [["cặp nào", "giàu electron?"], ["cặp electron", "đến được đâu?"], ["cái gì", "ở lại?"], ["hai đầu có", "gặp được không?"], ["đèo nào", "thấp nhất?"]] };
  var NAMES = { en: ["electrons", "places", "charges", "shape", "hill"], vi: ["electron", "vị trí", "điện tích", "hình dạng", "ngọn đồi"] };
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = SHUT[v.mol - 1];
      return { open: s && v.gate >= s ? s - 1 : v.gate, say: v.gate === 0 ? "start" : s && v.gate > s ? "shut" : "g" + v.mol + v.gate };
    },
    draw: function (v, m, t) {
      var lang = t.lang === "vi" ? "vi" : "en", s = SHUT[v.mol - 1], q = MEET[v.mol - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, words, size, fill, anchor) {
        out.push('<text class="lab" style="stroke:none;font-size:' + size + "px" + (fill ? ";fill:" + fill : "") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "middle") + '">' + words + "</text>");
      }
      function put(d, x, y) { out.push('<g transform="translate(' + t.f2(x) + "," + y + ')">' + d[1] + "</g>"); return x + d[0]; }
      var end = v.gate === 5 || (s && v.gate >= s), y = 38, x = put(q[0], 14, y);
      text(x + 16, y + 5, "+", 14);
      x = put(q[1], x + 32, y) + 16;
      out.push('<path class="line" d="M' + t.f2(x) + " " + y + "h34m-7 -4l7 4l-7 4" + '"/>');
      x += 52;
      if (!end) text(x + 6, y + 6, "?", 18, INKS[0]);
      else if (q[2]) put(q[2], x, y);
      else text(x, y + 5, lang === "vi" ? "gần như không có gì" : "nearly nothing", 12, "", "start");
      out.push('<path class="muted" d="M8 134H400M8 144H400M400 139h14m-6 -4l6 4l-6 4"/>');
      NAMES[lang].forEach(function (name, i) {
        var k = i + 1, gx = 46 + 80 * i, here = k === v.gate, shut = s === k && v.gate >= k, past = s && k > s && v.gate >= s, c = INKS[i];
        out.push("<g" + (past ? ' opacity="0.3"' : "") + ">");
        out.push('<path d="M' + (gx - 14) + " 160V118a14 14 0 0 1 28 0V160" + '" fill="' + c + '" fill-opacity="' + (here ? 0.18 : 0) + '" stroke="' + c + '" stroke-width="' + (here ? 3.6 : 2.4) + '"/>');
        if (shut) out.push('<path d="M' + (gx - 7) + " 160V108m7 52V105m7 55V108" + '" fill="none" stroke="' + c + '" stroke-width="1.8"/>');
        text(gx, 95, String(k), 13, c);
        text(gx, 179, ASK[lang][i][0], 10.5); text(gx, 193, ASK[lang][i][1], 10.5); text(gx, 209, name, 11, c);
        out.push("</g>");
      });
      var at = v.gate === 0 ? 14 : 46 + 80 * ((s ? Math.min(v.gate, s) : v.gate) - 1) - (s && v.gate >= s ? 24 : 0);
      out.push('<circle class="dot" cx="' + at + '" cy="139" r="6"/>');
      return out.join("");
    },
  };
})());
