/* F2, chapter 12: the fields of a notebook page on the left, the questions of a stranger on the right; see figure.yaml. */
chbFigure("page-builder", (function () {
  var W = 420, H = 262, INK = "#1F3F77", ASK = "#B3471B", OK = "#0F6868";
  var F = [
    ["Date", "Ngày", "Tue 14 April 2026", "Thứ Ba 14/4/2026"],
    ["Aim", "Mục đích", "part sand, salt, clips", "tách cát, muối, kẹp"],
    ["Plan", "Kế hoạch", "magnet, water, filter", "nam châm, nước, lọc"],
    ["Risk", "Rủi ro", "magnet; button battery", "nam châm; pin cúc áo"],
    ["What I did", "Việc tôi làm", "50 mL, 40 °C, stirred ...", "50 mL, 40 °C, khuấy ..."],
    ["What I saw", "Điều tôi thấy", "cloudy, no salt seen", "đục, không thấy muối"],
    ["Numbers", "Con số", "12.6 - 3.0 = 9.6 g", "12,6 - 3,0 = 9,6 g"],
    ["What I think", "Điều tôi nghĩ", "next time weigh filter 1", "lần sau cân giấy lọc 1"]
  ];
  // the question, and the number of the field that answers it (from 1); the last one comes with field 5
  var Q = [
    ["Which Tuesday?", "Thứ Ba nào?", 1], ["How much of each was in it?", "Mỗi thứ có bao nhiêu?", 7],
    ["Out with what?", "Lấy ra bằng gì?", 5], ["How much water?", "Bao nhiêu nước?", 5],
    ["Filtered through what?", "Lọc qua cái gì?", 5], ["The rest of what?", "Phần còn lại của gì?", 5],
    ["Warmed to what?", "Ấm đến đâu?", 5], ["What does \u201cwell\u201d look like?", "\u201cTốt\u201d là thế nào?", 6],
    ["Grams? With the dish?", "Gam? Kể cả đĩa?", 7], ["How long did you stir?", "Bạn khuấy bao lâu?", 0]
  ];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function open(q, n) { return q[2] === 0 ? n >= 5 : n < q[2]; }
  function text(x, y, s, style, size) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="start" style="font-size:' + (size || 11.5) + "px;" + (style || "") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.fields;
      return {
        open: Q.filter(function (q) { return open(q, n); }).length,
        say: n === 0 ? "empty" : n === 5 ? "did" : n === 8 ? "last" : n >= 2 && n <= 4 ? "silent" : "answers"
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      F.forEach(function (f, i) {
        var y = 12 + 30 * i, on = i < v.fields;
        out.push('<rect x="8" y="' + y + '" width="212" height="30" stroke-width="0.8" style="' + ink("stroke", "#5F6B78") + ";" + ink("fill", "#E0C46A") + ";fill-opacity:" + (on ? 0.2 : 0) + '"/>');
        out.push(text(14, y + 19, f[vi], on ? ink("fill", OK) + ";font-weight:600" : "opacity:0.6"));
        if (on) out.push(text(92, y + 19, f[2 + vi], ink("fill", INK) + ";font-style:italic"));
      });
      Q.forEach(function (q, i) {
        var y = 25 + 25 * i, on = open(q, v.fields), waits = q[2] === 0 && !on;
        if (waits) return;
        out.push('<circle cx="240" cy="' + (y - 4) + '" r="5.5" stroke-width="1.2" style="' + ink("stroke", on ? ASK : OK) + ";" + (on ? ink("fill", ASK) : "fill:none") + '"/>');
        out.push(text(252, y, q[vi], on ? "" : "opacity:0.5;text-decoration:line-through"));
      });
      return out.join("");
    },
  };
})());
