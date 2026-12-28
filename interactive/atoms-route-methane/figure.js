/* P2, chapter 3: one mole of a gas burns, on paper, over single atoms. The steps are: the fuel comes apart, the oxygen comes
   apart, carbon dioxide forms, water forms. Heights in kJ/mol from thermo/nbs270.yaml. The end is added up from the four
   steps, and the checks compare it with the values of formation. */
chbFigure("atoms-route-methane", (function () {
  var W = 440, H = 290, TEAL = "#0F6868", IN = "#0284C7", OUT = "#B45309";
  var C = 716.68, HY = 217.97, O = 249.17, CO2 = -393.51, WATER = -241.82;
  // name, carbon, hydrogen, oxygen, height of the fuel
  var FUELS = [["CH4", 1, 4, 0, -74.81], ["C2H6", 2, 6, 0, -84.68], ["C2H4", 2, 4, 0, 52.26], ["C2H2", 2, 2, 0, 226.73],
    ["H2", 0, 2, 0, 0], ["CO", 1, 0, 1, -110.52]];

  function y(h) { return 214 - 0.039 * h; }
  function round(x) { x = Math.round(x * 100) / 100; return x === 0 ? 0 : x; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function name(s) { return s.replace(/([A-Z])(\d)/g, '$1<tspan dy="3" font-size="8">$2</tspan><tspan dy="-3">\u200b</tspan>'); }
  function amount(n) { return n === 1 ? "" : (n >= 1 ? Math.floor(n) : "") + (n % 1 ? "½" : "") + " "; }
  function part(n, s) { return n ? [amount(n) + s] : []; }
  function text(c, x, yy, s, anchor, more) {
    return '<text class="' + c + '" x="' + x + '" y="' + yy.toFixed(1) + '" text-anchor="' + anchor + '"' + (more || "") + ">" + s + "</text>";
  }
  function rung(x0, x1, h, words, below) {
    return '<line x1="' + x0 + '" y1="' + y(h).toFixed(1) + '" x2="' + x1 + '" y2="' + y(h).toFixed(1) + '" stroke-width="3" ' + ink("stroke", TEAL) + "/>" +
      text("lab", (x0 + x1) / 2, y(h) + (below ? 15 : -7), name(words), "middle");
  }
  function arrow(x, a, b, words, side) {
    var ya = y(a), yb = y(b), at = ya + (b < 0 && a > 1000 ? 0.28 : 0.5) * (yb - ya), up = b > a, colour = up ? IN : OUT, s = up ? 1 : -1;
    return '<line x1="' + x + '" y1="' + ya.toFixed(1) + '" x2="' + x + '" y2="' + (yb + 5 * s).toFixed(1) + '" stroke-width="2.6" ' + ink("stroke", colour) + "/>" +
      '<polygon points="' + x + "," + yb.toFixed(1) + " " + (x - 4.5) + "," + (yb + 9 * s).toFixed(1) + " " + (x + 4.5) + "," + (yb + 9 * s).toFixed(1) + '" ' + ink("fill", colour) + "/>" +
      '<text font-size="12" x="' + (x + 8 * side) + '" y="' + (at + 4).toFixed(1) + '" text-anchor="' + (side > 0 ? "start" : "end") + '" ' + ink("fill", colour) + ">" +
      name(words) + " " + (up ? "+" : "\u2212") + Math.abs(b - a).toFixed(2) + "</text>";
  }
  function account(v) {
    var f = FUELS[v.fuel - 1], c = f[1], h = f[2], o = f[3], ox = c + h / 4 - o / 2;
    return { c: c, h: h, ox: ox, atomsO: o + 2 * ox, name: f[0], steps: [
      ["", c * C + h * HY + o * O - f[4]], ["", ox * 2 * O], ["", -c * (C + 2 * O - CO2)], ["", -h / 2 * (2 * HY + O - WATER)]].map(function (s, k) {
        return [[f[0], amount(ox) + "O2", amount(c) + "CO2", amount(h / 2) + "H2O"][k], s[1]]; }) };
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = account(v), up = 0, down = 0;
      a.steps.slice(0, v.step).forEach(function (s) { if (s[1] > 0) up += s[1]; else down -= s[1]; });
      var left = a.steps.slice(v.step).some(function (s) { return Math.abs(s[1]) > 1e-9; });
      return { up: round(up), down: round(down), here: round(up - down),
        say: !left ? "end" : v.step === 0 ? "start" : v.step === 1 ? "up" : v.step === 2 || down === 0 ? "top" : "down" };
    },
    draw: function (v, m, t) {
      var a = account(v), at = 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var top = a.steps[0][1] + a.steps[1][1], end = top + a.steps[2][1] + a.steps[3][1];
      out.push(text("lab", 4, 12, "H (kJ/mol)", "start"));
      out.push(rung(20, 170, 0, [a.name + "(g)", amount(a.ox) + "O2(g)"].join(" + "), true));
      if (v.step >= 2) out.push(rung(60, 380, top, part(a.c, "C(g)").concat(part(a.h, "H(g)"), part(a.atomsO, "O(g)")).join(" + ")));
      a.steps.slice(0, v.step).forEach(function (s, k) {
        if (Math.abs(s[1]) > 1e-9) out.push(arrow(k < 2 ? 100 : 340, at, at + s[1], s[0], k < 2 ? 1 : -1));
        at += s[1];
      });
      if (m.say === "end") {
        out.push('<line x1="170" y1="' + y(0) + '" x2="436" y2="' + y(0) + '" stroke-width="1" stroke-dasharray="4 3" ' + ink("stroke", TEAL) + "/>");
        out.push(rung(286, 436, end, part(a.c, "CO2(g)").concat(part(a.h / 2, "H2O(g)")).join(" + "), true));
        out.push('<text font-size="12" x="436" y="' + (y(0) - 6).toFixed(1) + '" text-anchor="end" ' + ink("fill", OUT) + ">\u2212" + Math.abs(m.here).toFixed(2) + "</text>");
      }
      return decimals(out.join(""), t);
    },
  };
})());
