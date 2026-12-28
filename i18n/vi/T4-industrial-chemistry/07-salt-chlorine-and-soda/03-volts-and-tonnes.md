---
title: Vôn và tấn
source: content/T4-industrial-chemistry/07-salt-chlorine-and-soda/03-volts-and-tonnes.md
source_hash: 1b63042e
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần lớn nhà máy trong tập này mua một nguyên liệu thô và đốt ít nhiên liệu. Nhà máy này thì mua điện. Với một nhà máy có các bình điện phân, hoá đơn của công ty điện là hoá đơn lớn nhất. Vì vậy rất đáng để biết chính xác một vôn mua được gì, và một ampe mua được gì. Đó là hai món hàng khác nhau.

## Ampe làm ra chlorine, vôn tốn tiền {#sec:brn-law}

Định luật Faraday nói thế này (@eq:cor-faraday): mỗi mol chlorine cần hai mol electron. Một bình cho bao nhiêu chlorine là tuỳ vào *điện tích*, và không tuỳ vào gì khác. Điện áp cao hơn không cho thêm lấy một gam.

::: example ex:brn-current (Một bình, một ngày)
Một dòng điện 100 000 A chạy qua một bình điện phân trong một ngày. Nó cho bao nhiêu chlorine?

Điện tích là $10^5 \cdot 86{\,}400 = \qty{8.64e9}{C}$. Hãy chia cho $2F$, và bạn có $8{,}64 \cdot 10^9/(2 \cdot 96{\,}485) = 44{\,}800$ mol chlorine. Nhân với 70,90 g/mol, đó là \qty{3.17}{t}.

*Nhìn lại.* Một trăm nghìn ampe là dòng điện khổng lồ. Cái ấm điện trong bếp nhà bạn lấy mười ampe. Vậy mà tất cả chỗ ấy mỗi ngày chỉ làm ra ba tấn, một chiếc xe tải nhỏ. Đó là lí do một nhà máy có nhiều bình, bình nọ nối tiếp bình kia. Cùng một dòng điện đi qua tất cả, và trong mỗi bình nó đều làm ra chlorine.
:::

Còn điện áp? Một điện tích đi qua một điện áp thì tốn năng lượng, bằng tích của hai số ấy. Với điều này, chúng ta viết được dòng có ích nhất của chương.

::: law law:brn-energy-per-tonne (Lượng điện cho một tấn) {lean="none: suy ra từ định luật Faraday và công của một điện tích trong một điện áp"}
Một bình điện phân chạy ở điện áp $U$, và phần $f_I$ của dòng điện làm ra sản phẩm. Nếu một mol sản phẩm có khối lượng mol $M$ cần $z$ mol electron thì lượng điện cho mỗi đơn vị khối lượng là

$$ e = \frac{z F U}{M f_I}. $$ {#eq:brn-energy}
:::

::: derivation der:brn-energy (Dòng ấy từ đâu ra)
Khối lượng $m$ cần $m/M$ mol sản phẩm, vậy là $z m/M$ mol electron, với điện tích $zFm/M$. Chỉ phần $f_I$ của toàn bộ điện tích chạy qua làm được việc này. Vậy điện tích chạy qua phải lớn hơn, $Q = zFm/(M f_I)$. Năng lượng của nó là $QU$. Hãy chia cho $m$, và @eq:brn-energy đứng đó.
:::

Trong dòng ấy không có thời gian, và cũng không có cỡ của bình. Đó là tin tốt: bạn có thể kiểm tra lời của bất kì nhà sản xuất nào bằng hai con số trên chính trang của họ.

::: example ex:brn-one-volt (Một vôn tốn bao nhiêu?)
Hãy lấy một vôn và giả sử dòng điện được dùng trọn vẹn, $f_I = 1$. Với chlorine thì $z = 2$ và $M = \qty{70.90}{g/mol}$:

$$ e = \frac{2 \cdot \qty{96485}{C/mol} \cdot \qty{1}{V}}{\qty{70.90}{g/mol}} = \qty{2722}{J/g} = \qty{2.722}{GJ/t} = 756\ \text{kWh/t}. $$

Một kilôoát giờ là 3,6 MJ, nên mới có bước cuối. Vậy *mỗi vôn tốn 756 kWh cho một tấn chlorine*. Ở điện áp nhỏ nhất, 2,19 V, đó là 1656 kWh, và ở 3,0 V là 2268 kWh. Mức nhỏ nhất bằng 73 phần trăm của mức thật.

Với một tấn xút, cũng một vôn ấy tốn ít hơn, vì đi cùng một tấn chlorine có hơn một tấn xút: $756/1{,}128 = 670\ \text{kWh/t}$.

*Nhìn lại.* Một bình, một hoá đơn, và hai con số cho nó. Ai nói "2000 kWh cho một tấn" thì phải nói *một tấn gì*. Trong nghề này, phần lớn báo cáo tính cho một tấn xút.
:::

Hãy thử nó với một bình thật. Một bài báo năm 2014 cho biết một bình hiện đại chạy ở 3,10 V và cần 2130 kWh cho một tấn sodium hydroxide [@botte2014]. Nếu dùng được một trăm phần trăm dòng điện thì đó là $3{,}10 \cdot 670 = 2077\ \text{kWh}$. Vậy $f_I = 2077/2130 = 0{,}975$. Cứ bốn mươi electron thì mất một. Ở đây bạn nhìn thấy số ít ion hydroxide chen qua vách sai chiều (@sec:brn-choose). Không ai cho chúng ta biết con số của chúng. Chúng ta tìm ra nó trong hai con số khác.

## Các vôn đi đâu? {#sec:brn-volts}

Điện áp trả tiền cho một cuộc leo dốc. Cái dốc ít nhất phải cao bao nhiêu? Hãy lấy năng lượng Gibbs của @eq:brn-cell. Khi các ion ở trong nước, muối tự rút khỏi phương trình:

$$ \ce{2Cl- + 2H2O -> Cl2 + H2 + 2OH-}, \qquad \Delta G^\circ = +\qty{422}{kJ}. $$ {#eq:brn-gibbs}

Con số này lấy từ các bảng [@wagman1968]. Với $\Delta G = -zFE$, cái dốc cao $422{\,}000/(2 \cdot 96{\,}485) = \qty{2.19}{V}$. Dưới mức ấy, bình không cho gì cả, dù bạn chờ bao lâu.

(Ở Tập P2, cái dốc là 1,77 V, trong @fig:cor-which-ion-first. Nước ở đó trung tính. Trong một bình thật, hydrogen sinh ra trong xút đặc. Mỗi bậc pH tốn 0,059 V, và bảy bậc là 0,41 V. $1{,}77 + 0{,}41 = 2{,}18$, và hai kết quả khớp nhau.)

Một bình thật cần khoảng ba vôn. Phần còn lại là gì?

::: figure fig:brn-where-volts {fig=t4-07-where-the-volts-go width=1}
Điện áp của hai bình chia làm ba phần: cái dốc mà tự nhiên đòi, phần mất trong kim loại, và mọi thứ còn lại (điện cực, nước muối, vách). Tính từ hai phần mất và tỉ lệ của chúng trong [@botte2014]. Chúng tôi không tìm được nguồn mở nào chia nhỏ phần cuối cùng.
:::

- *Kim loại.* Dòng điện chạy qua các thanh, các bu lông và các tấm, và cái nào cũng có điện trở. Trong một bình có màng, phần này là 0,37 V, tức 12 phần trăm [@botte2014]. Nó chẳng làm ra gì ngoài nhiệt.
- *Các điện cực.* Một phản ứng không chạy không công, ngay cả khi xuống dốc. Nó cần đẩy thêm một chút, đó là quá thế (@def:btv-overpotential). Trong những năm 1950, một tấn xút cần khoảng 4000 kWh, và năm 1998 khoảng 2500 [@botte2014]. Các điện cực tốt hơn góp một phần lớn vào đó, và cách thiết kế bình tốt hơn góp phần còn lại.
- *Nước và vách.* Các ion phải bơi từ tấm này sang tấm kia, và xuyên qua lớp nhựa. Hai tấm càng gần nhau thì đường càng ngắn.

Phần thứ hai và phần thứ ba lớn lên theo dòng điện. Vậy bình cho người ta một lựa chọn mà ví tiền của giám đốc cảm thấy ngay: chạy nhanh thì mỗi tấn tốn nhiều hơn, còn chạy chậm thì mỗi tấn tốn ít hơn nhưng phải có nhiều bình hơn.

::: figure fig:brn-slide {fig=t4-07-volts-against-current interactive=volts-and-gap width=1}
Điện áp của một bình theo dòng điện trên mỗi mét vuông. Mô hình: $U = 2{,}40 + j\,(0{,}10 + 0{,}017\,d)$, với $j$ tính bằng kA/m² và khe hở $d$ tính bằng mm. Chúng tôi chọn hai độ dốc sao cho một bình không có khe hở có 3,10 V ở 7 kA/m², như bình trong [@botte2014]. Trong sách trên mạng, hai thanh trượt thay đổi dòng điện và khe hở.
:::

::: check chk:brn-read-meter (Đọc đồng hồ)
::: figure fig:brn-check-meter {fig=t4-07-check-read-the-meter width=1}
Ba bình điện phân và đồng hồ của chúng. Cả ba cùng cỡ, và ở cả ba, dòng điện được dùng hết vào sản phẩm.
:::

1. Trong một giờ, bình nào làm ra nhiều chlorine nhất?
2. Bình nào cần ít điện nhất cho một tấn chlorine? Hãy tính.
3. Người chủ của bình C nói: "Tôi vặn vôn lên, nên tôi được nhiều hơn." Đúng là người ấy được nhiều hơn A. Lí do thật là gì?
:::

## Một khách hàng biết chờ {#sec:brn-grid}

Với cả thế giới thì chuyện này là bao nhiêu?

::: example ex:brn-world (Mọi bình điện phân của thế giới)
Hãy lấy 112 triệu tấn chlorine cho năm 2025 [@wikipediachlorine2026] và khoảng 2500 kWh cho một tấn xút [@wikipediachloralkali2026]. Đi cùng chlorine là $112 \cdot 1{,}128 = 126$ triệu tấn xút. Chúng cần $126 \cdot 10^6 \cdot 2500 = 3{,}16 \cdot 10^{11}$ kWh, tức 316 TWh trong một năm. Đó là công suất 36 gigaoát, suốt ngày suốt đêm, như của khoảng ba mươi sáu nhà máy điện lớn.

*Nhìn lại.* Đây là số tròn của chúng tôi chứ không phải một phép đếm. Không phải mọi chlorine đều đến từ những bình như thế, và các bình mới hơn cần ít hơn 2500 kWh. Con số nói chuyện này lớn cỡ nào, chênh lệch trong vài chục phần trăm.
:::

Với một lưới điện, một khách hàng như thế rất đáng kể. Ban đêm có gió thì điện thừa, và điện rẻ. Một buổi tối lặng gió thì điện đắt. Bình điện phân có thể đi theo điều này một phần. Nó chạy được từ dòng điện nhỏ đến dòng điện lớn, và ở mức nào chlorine và xút cũng như nhau. Có đáng công không?

::: figure fig:brn-grid {fig=t4-07-follow-the-grid width=1}
Một ngày có giờ rẻ, giờ vừa và giờ đắt, và hai cách chạy một bình: luôn luôn ở 5 kA/m², hoặc ở 7, 5 và 3. Trong một ngày, cả hai làm ra lượng như nhau. Giá điện tự nghĩ ra, điện áp lấy từ mô hình của @fig:brn-slide.
:::

Hãy tính cho một tấn xút. Bình chạy đều có 2,90 V suốt ngày, vậy là $2{,}90 \cdot 670 = 1943\ \text{kWh}$, với giá trung bình 77 euro cho một megaoát giờ: 149 euro. Bình kia có 3,10 V trong các giờ rẻ, 2,90 V trong các giờ vừa và 2,70 V trong các giờ đắt. Nhưng phần lớn xút của nó ra đời trong các giờ rẻ. Điện áp trung bình của nó, tính theo tỉ trọng của dòng điện, là 2,95 V, nên nó cần 1979 kWh, tức là *nhiều hơn*. Vậy mà nó chỉ trả 115 euro.

Thế là bình chạy theo lưới điện lãng phí 2 phần trăm điện và tiết kiệm 23 phần trăm tiền. Có một giới hạn: chlorine không được chứa với lượng lớn, nên ai lấy chlorine thì cũng phải theo kịp. Và các tấm kim loại cùng bức vách phải chịu đựng lên lên xuống xuống trong nhiều năm. Chương 13 sẽ trở lại với những nhà máy chạy theo lưới điện.
