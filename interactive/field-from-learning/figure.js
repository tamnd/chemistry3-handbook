/* Q2, chapter 9: the stations of a force field that learns; see figure.yaml. */
chbFigure("field-from-learning", (function () {
  var W = 460, H = 250, HUE = ["#1D4ED8", "#0F6868", "#C2410C", "#6B7280"], SAY = ["compute", "match", "move", "ask", "back"];
  var BOX = [[10, 40, 134, 78], [163, 40, 134, 78], [316, 40, 134, 78], [230, 160, 220, 60]];
  var EN = [["1  compute", "many small shapes", "with electrons"], ["2  match", "a function with", "many thousand numbers"], ["3  move", "the balls with", "this function"], ["4  ask at each step", "is this shape known?"]];
  var VI = [["1  tính", "nhiều hình dạng nhỏ", "có electron"], ["2  khớp", "một hàm với rất", "nhiều con số"], ["3  đẩy", "các quả cầu", "bằng hàm này"], ["4  hỏi ở mỗi bước", "hình này đã biết chưa?"]];
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function way(d, head, on, hue) {
    var c = on ? ink(hue) : "var(--ink, #1a1a1a)", o = on ? 1 : 0.35;
    return '<path d="' + d + '" style="fill:none;stroke:' + c + ";stroke-width:" + (on ? 3 : 1.4) + ";opacity:" + o + '"/><path d="' + head + '" style="fill:' + c + ";opacity:" + o + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { electrons: v.at === 1 || v.at === 5 ? 1 : 0, say: SAY[v.at - 1] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', L = vi ? VI : EN, at = v.at;
      BOX.forEach(function (b, i) {
        var on = at === i + 1 || (at === 5 && i === 0);
        out += '<rect x="' + b[0] + '" y="' + b[1] + '" width="' + b[2] + '" height="' + b[3] + '" rx="4" style="fill:color-mix(in srgb, ' + HUE[i] + " " + (on ? 22 : 6) + "%, var(--paper, #ffffff));stroke:" + ink(HUE[i]) + ";stroke-width:" + (on ? 3 : 1.2) + '"/>';
        L[i].forEach(function (s, j) { out += text("num", b[0] + b[2] / 2, b[1] + b[3] / 2 + 4 + 19 * (j - (L[i].length - 1) / 2), s); });
      });
      out += way("M144 79H156", "M163 79l-9 -5v10z", at === 2, HUE[1]) + way("M297 79H309", "M316 79l-9 -5v10z", at === 3, HUE[2]);
      out += way("M410 118V152", "M410 160l-5 -9h10z", at === 4, HUE[3]) + way("M350 160V126", "M350 118l-5 9h10z", at === 4, HUE[2]);
      out += way("M230 190H77V126", "M77 118l-5 9h10z", at === 5, HUE[0]);
      return out + text("num", 342, 143, vi ? "rồi" : "yes", "end") + text("num", 150, 182, vi ? "chưa: tính trước" : "no: compute it first");
    }
  };
})());
