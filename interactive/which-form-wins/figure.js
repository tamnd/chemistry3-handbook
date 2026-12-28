/* E3, chapter 3: a path of temperature for cocoa butter, and the crystal forms that it leaves; see figure.yaml. */
chbFigure("which-form-wins", (function () {
  var W = 460, H = 280, X0 = 40, X1 = 300, Y0 = 244, Y1 = 26, TM = [17.3, 23.3, 25.5, 27.5, 33.8, 36.3], NAME = ["I", "II", "III", "IV", "V", "VI"];
  var INK = ["#0369A1", "#0369A1", "#7C3AED", "#7C3AED", "#B45309", "#B45309"], ROW = [232, 200, 168, 136, 92, 60], GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function w(c) { return Y0 - (c - 14) / 38 * (Y0 - Y1); }
  function text(x, y, s, anchor, css) { return '<text class="' + (css || "num") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function state(i, v) { var top = Math.max(v.low, v.warm); return i === 5 || TM[i] <= v.low ? 0 : TM[i] <= top ? 1 : 2; }   // 0 no seed, 1 seed that melts again, 2 seed that stays
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var came = 0, stay = 0, i;
      for (i = 0; i < 6; i++) { var s = state(i, v); if (s > 0) came++; if (s > 1) stay++; }
      return { came: came, stay: stay, say: stay === 0 ? "none" : stay > 1 ? "mixed" : came === 1 ? "patient" : "five" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", top = Math.max(v.low, v.warm), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      var said = vi ? ["không có mầm", "có mầm, rồi chảy", "mầm còn lại"] : ["no seed", "seed, then melts", "seed stays"];
      out += '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>';
      for (k = 20; k <= 50; k += 10) out += '<line class="axis" x1="' + (X0 - 4) + '" y1="' + w(k).toFixed(1) + '" x2="' + X0 + '" y2="' + w(k).toFixed(1) + '"/>' + text(X0 - 8, w(k) + 4, t.num(k, 0), "end");
      out += text(X0 - 4, 14, "°C") + text((X0 + X1) / 2, 266, vi ? "thời gian" : "time");
      for (k = 0; k < 6; k++) {
        var s = state(k, v), y = w(TM[k]);
        out += '<line x1="' + X0 + '" y1="' + y.toFixed(1) + '" x2="' + X1 + '" y2="' + y.toFixed(1) + '" stroke-width="1.1" stroke-dasharray="2 3" ' + ink("stroke", INK[k]) + "/>";
        out += '<line x1="' + X1 + '" y1="' + y.toFixed(1) + '" x2="' + (X1 + 14) + '" y2="' + ROW[k] + '" stroke-width="0.8" ' + ink("stroke", INK[k]) + "/>";
        out += '<rect x="' + (X1 + 18) + '" y="' + (ROW[k] - 6) + '" width="12" height="12" rx="2" stroke-width="1.6" ' + (s === 2 ? ink("fill", INK[k]) + ' stroke="none"' : 'fill="none" stroke="' + (s ? INK[k] : GREY) + '"') + "/>";
        if (s === 1) out += '<path d="M' + (X1 + 18) + " " + (ROW[k] + 6) + "l12 -12" + '" stroke-width="1.6" ' + ink("stroke", INK[k]) + "/>";
        out += text(X1 + 48, ROW[k] + 4, NAME[k]) + text(X1 + 62, ROW[k] + 4, said[s], "start", "lab");
      }
      var path = [[0, 50], [34, 50], [88, v.low], [124, v.low], [146, top], [196, top], [258, 18]];
      out += '<path d="' + path.map(function (p, i) { return (i ? "L" : "M") + (X0 + p[0]).toFixed(1) + " " + w(p[1]).toFixed(1); }).join("") + '" fill="none" stroke-width="3" stroke-linejoin="round" ' + ink("stroke", "#1F2937") + "/>";
      return out;
    },
  };
})());
