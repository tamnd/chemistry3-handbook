/* F2, chapter 5: the last drops. Ten drops of 0.05 mL are missing at the start; a drop too few or too many changes the volume. */
chbFigure("fill-to-the-ring", (function () {
  var W = 440, H = 280, RING = 150, K = 7, SIZE = [10, 100, 1000], NECK = [7, 12, 20], WATER = "#A3BED5", LINE = "#3E78A8", MARK = "#B3472F";

  function rise(ml, d) { return 4000 * ml / (Math.PI * d * d); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var extra = 0.05 * (v.drops - 10), full = SIZE[v.size - 1];
      return { over: v.drops === 10 ? 0 : rise(extra, NECK[v.size - 1]), wrong: v.drops === 10 ? 0 : 100 * (full / (full + extra) - 1), say: v.drops < 10 ? "low" : v.drops > 10 ? "high" : "ring" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = NECK[v.size - 1], r = K * d / 2, x = 140, y = RING - K * m.over, k, a;
      out.push('<path d="M' + t.f2(x - r) + " " + t.f2(y - 6) + "Q" + x + " " + t.f2(y + 6) + " " + t.f2(x + r) + " " + t.f2(y - 6) + "V270H" + t.f2(x - r) + 'Z" fill="' + WATER + '"/>');
      out.push('<path d="M' + t.f2(x - r) + " " + t.f2(y - 6) + "Q" + x + " " + t.f2(y + 6) + " " + t.f2(x + r) + " " + t.f2(y - 6) + '" fill="none" stroke="' + LINE + '" stroke-width="2"/>');
      out.push('<path d="M' + t.f2(x - r) + " 34V270M" + t.f2(x + r) + ' 34V270" fill="none" stroke="#1a1a1a" stroke-width="2"/>');
      out.push('<line x1="' + t.f2(x - r - 14) + '" y1="' + RING + '" x2="' + t.f2(x + r + 14) + '" y2="' + RING + '" stroke="#1a1a1a" stroke-width="2.5"/>');
      out.push('<path d="M' + (x - 9) + " 0V12L" + (x - 3) + " 30H" + (x + 3) + "L" + (x + 9) + ' 12V0" fill="#E4ECF3" stroke="#1a1a1a" stroke-width="1.4"/>');
      if (v.drops < 20 && v.drops !== 10) out.push('<circle cx="' + x + '" cy="46" r="8" fill="' + WATER + '" stroke="' + LINE + '"/>');
      out.push('<text class="lab" x="' + t.f2(x + r + 20) + '" y="' + (RING + 5) + '">' + (vi ? "vạch" : "ring") + "</text>");
      out.push('<text class="lab" x="345" y="250" text-anchor="middle">' + SIZE[v.size - 1] + " mL</text>");
      /* the ruler of the error: each flask has its own scale, ten drops to each side */
      a = 100 * 0.5 / SIZE[v.size - 1];
      out.push('<line class="axis" x1="270" y1="150" x2="420" y2="150"/><line class="ref" x1="345" y1="112" x2="345" y2="162"/>');
      for (k = -1; k <= 1; k++) {
        out.push('<line class="axis" x1="' + (345 + 70 * k) + '" y1="146" x2="' + (345 + 70 * k) + '" y2="154"/>');
        out.push('<text class="num" x="' + (345 + 70 * k) + '" y="174" text-anchor="middle">' + (k ? (k > 0 ? "+" : "−") + String(a).replace(".", vi ? "," : ".") + " %" : "0") + "</text>");
      }
      k = 345 + 70 * m.wrong / a;
      out.push('<path d="M' + t.f2(k) + " 146L" + t.f2(k - 7) + " 130H" + t.f2(k + 7) + 'Z" fill="' + MARK + '"/>');
      out.push('<text class="lab" x="345" y="98" text-anchor="middle">' + (vi ? "nồng độ sai lệch" : "concentration wrong by") + "</text>");
      return out.join("");
    },
  };
})());
