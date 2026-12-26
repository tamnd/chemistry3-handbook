/* B3, chapter 1: six suspects and five tests. After each test a box is out (pale), out with a doubt (broken edge) or needed (strong).
   The still twin is figs/B3/b3-01-what-was-still-possible.py. */
chbFigure("what-was-still-possible", (function () {
  var W = 440, H = 270, STATES = ["oooooo", "dooooo", "dxoooo", "dxddoo", "dxddno", "xxxxno"];
  var NAMES = { en: ["protein", "RNA", "sugars", "fat", "DNA", "a trace"], vi: ["protein", "RNA", "đường", "chất béo", "DNA", "một chút tạp"] };
  var TESTS = {
    en: ["No test yet.", "Enzymes that cut protein: it still works.", "An enzyme that cuts RNA: it still works.", "A search for sugars and fat: none found.",
      "An extract that cuts DNA: the liquid is dead.", "The pure enzyme for DNA, 1948: dead again."],
    vi: ["Chưa có phép thử nào.", "Enzyme cắt protein: vẫn còn tác dụng.", "Enzyme cắt RNA: vẫn còn tác dụng.", "Tìm đường và chất béo: không thấy.",
      "Dịch chiết cắt DNA: chất lỏng mất tác dụng.", "Enzyme tinh khiết cắt DNA, 1948: lại mất."],
  };
  function count(s, letters) { return s.split("").filter(function (a) { return letters.indexOf(a) >= 0; }).length; }
  function text(cls, x, y, s, more) { return '<text class="' + cls + '" x="' + x + '" y="' + y + '" text-anchor="middle"' + (more || "") + ">" + s + "</text>"; }
  function mix(hex) { return "color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = STATES[v.step];
      return { open: count(s, "on"), doubt: count(s, "d"), say: ["start", "protein", "rna", "search", "extract", "pure"][v.step] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? "vi" : "en", s = STATES[v.step], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += text("lab", W / 2, 30, TESTS[vi][v.step]);
      NAMES[vi].forEach(function (name, k) {
        var x = 20 + 136 * (k % 3), y = 58 + 84 * Math.floor(k / 3), a = s[k];
        var ink = a === "n" ? "#1E3A8A" : a === "x" ? "#9AA3AF" : "#4B5563", gone = a === "x" || a === "d";
        out += '<rect x="' + x + '" y="' + y + '" width="124" height="64" rx="8" fill="' + (gone ? "none" : ink) + '" fill-opacity="' + (a === "n" ? 0.28 : 0.12) + '" stroke-width="' + (a === "n" ? 3.4 : 1.6)
          + '" style="stroke:' + mix(ink) + '"' + (a === "d" ? ' stroke-dasharray="6 4"' : "") + (a === "x" ? ' stroke-opacity="0.5"' : "") + "/>";
        out += text("lab", x + 62, y + 37, name, a === "x" ? ' opacity="0.62"' : "");
      });
      return out + text("lab", W / 2, 250, vi === "vi" ? "nét đứt: loại, còn chút nghi ngờ · đậm: cần có" : "broken edge: out, with a doubt · strong: needed");
    },
  };
})());
