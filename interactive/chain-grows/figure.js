/* E1, chapter 10: a chain of instant glue grows by one unit with each step; see figure.yaml.
   The still picture is figs/E1/e1-10-chain-grows.py. */
chbFigure("chain-grows", (function () {
  var W = 400, H = 190, CHAIN = "#0F766E", WATER = "#0284C7", MINUS = "#1D4ED8", ROW = 7, STEP = 46;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  // place 0 is the water; the chain goes to the right in the first row, and back in the second one
  function at(k) { return k < ROW ? [38 + STEP * k, 58] : [38 + STEP * (2 * ROW - 1 - k), 124]; }
  function ball(p, r, hex, fill) {
    return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + r + '" fill="' + hex + '" fill-opacity="' + fill + '" stroke-width="1.4" ' + ink("stroke", hex) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { units: v.n + 1, mass: Math.round((18.015 + 125.127 * (v.n + 1)) * 1000) / 1000, say: v.n === 0 ? "start" : v.n < 3 ? "grow" : "more" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, p, q, last = v.n + 1, next;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k < last; k++) {
        p = at(k);
        q = at(k + 1);
        out.push('<path d="M' + p[0] + " " + p[1] + "L" + q[0] + " " + q[1] + '" stroke-width="3" ' + ink("stroke", "#52525B") + "/>");
      }
      out.push('<circle class="bg" cx="38" cy="58" r="10"/>', ball(at(0), 10, WATER, 0.45));
      for (k = 1; k <= last; k++) {
        p = at(k);
        out.push('<circle class="bg" cx="' + p[0] + '" cy="' + p[1] + '" r="15"/>', ball(p, 15, CHAIN, k === last ? 0.9 : 0.25));
      }
      p = at(last);
      out.push('<circle cx="' + (p[0] + 11) + '" cy="' + (p[1] - 13) + '" r="7.5" fill="' + MINUS + '"/><path d="M' + (p[0] + 7) + " " + (p[1] - 13) + 'h8" stroke="#fff" stroke-width="1.6"/>');
      // the unit that comes next, on its way
      next = at(last + 1);
      if (last + 1 === ROW) q = [next[0], next[1]];
      else q = [next[0] + (last + 1 < ROW ? 14 : -14), next[1]];
      out.push('<circle cx="' + q[0] + '" cy="' + q[1] + '" r="15" fill="none" stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", CHAIN) + "/>");
      out.push(text("num", 38, 34, vi ? "nước" : "water"), text("num", 200, 168, vi ? "đậm: đầu mạch đang dài ra; nét đứt: mắt xích kế tiếp" : "dark: the end that grows; dashed: the next unit"));
      return out.join("");
    },
  };
})());
