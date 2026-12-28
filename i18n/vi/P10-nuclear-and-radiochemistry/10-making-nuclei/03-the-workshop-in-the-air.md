---
title: Xưởng thợ trên không
source: content/P10-nuclear-and-radiochemistry/10-making-nuclei/03-the-workshop-in-the-air.md
source_hash: a8f0cbe6
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong lúc bạn đọc câu này, hơn mười tỉ tỉ hạt nhân carbon mới ra đời trong không khí. Không ai đặt hàng. Chúng được làm ra từ lâu đến mức số lượng của chúng không còn tăng nữa. Vì sao không?

## Carbon từ bầu trời {#sec:mkn-carbon-from-the-sky}

Các hạt từ vũ trụ, phần lớn là proton, rơi vào không khí. Trên cao, chúng đập vỡ các hạt nhân và làm bật ra neutron. Năm 1939, Serge Korff và những người khác tìm thấy chúng bằng máy đếm ở những độ cao lớn: khoảng hai neutron cho mỗi xentimét vuông của Trái Đất trong mỗi giây [@nobellibby1960].

Chúng đi đâu? Một neutron không bền, nhưng phần lớn bị bắt trước khi kịp phân rã. Oxygen (oxi) hầu như không nhận chúng. Hãy nhìn lại các khối lượng: một neutron chậm không làm bật được một hạt alpha ra khỏi oxygen-16, vì việc đó tốn 2,22 MeV. Nitrogen (nitơ) thì nhận. Nó chiếm bốn phần năm không khí, và với nó, bước này đi xuống, 0,63 MeV:
$$ {}^{14}_{7}\mathrm{N} + {}^{1}_{0}\mathrm{n} \to {}^{14}_{6}\mathrm{C} + {}^{1}_{1}\mathrm{p} . $$ {#eq:mkn-radiocarbon}

::: figure fig:mkn-sky {fig=p10-10-carbon-from-the-sky width=1}
Xưởng thợ. Một hạt nhanh từ vũ trụ đập vỡ một hạt nhân trên cao. Một neutron bật ra, gặp nitrogen, và một proton rời đi. Carbon-14 tìm được oxygen và đi xuống dưới dạng carbon dioxide.
:::

Khoảng một trong một trăm neutron, một neutron nhanh, đi lối khác với nitrogen. Nó tạo ra carbon-12 và một loại hydrogen (hiđro) nặng, tritium (triti) [@nobellibby1960]. Ở đó hai phép cộng cũng đúng, và bạn sẽ gặp phản ứng này trong bài thực hành trên giấy.

Carbon-14 thành carbon dioxide, và cây cối nhận lấy nó (@fig:mkn-sky). Tập S13 và Chương 7 dùng nó để đọc những vật cũ (@sec:dec-carbon). Ở đây, chúng tôi chỉ hỏi: có bao nhiêu?

## Một cái vòi và một lỗ thoát {#sec:mkn-tap-and-drain}

Có hai việc xảy ra với lượng có sẵn. Bầu trời thêm $R$ hạt nhân trong mỗi giây, lúc nào cũng gần cùng một số. Phân rã lấy đi $\lambda N$ trong mỗi giây, càng có nhiều thì càng lấy nhiều. Bạn biết hình ảnh này từ cái bồn tắm của Chương 3 (@fig:clk-bath), nhưng ở @fig:mkn-bath, cái vòi không bao giờ yếu đi.

::: figure fig:mkn-bath {fig=p10-10-bath-with-tap-and-drain width=1}
Một cái vòi chảy đều và một lỗ thoát ở đáy. Khi có ít nước thì ít nước chảy ra, và mực nước dâng lên. Mực nước càng cao thì chảy ra càng nhiều. Ở một mực nước nào đó, hai dòng bằng nhau, và nước đứng lại ở đó.
:::

Không cần tính toán gì cũng tìm được điểm cuối. Lượng có sẵn thôi tăng khi phần mất và phần được bằng nhau, $\lambda N = R$. Vậy giới hạn là
$$ N_\mathrm{lim} = \frac{R}{\lambda} = R\,\tau , $$ {#eq:mkn-limit}
tốc độ nhân với thời gian sống trung bình (@eq:clk-mean-life). *Một lượng có sẵn là một dòng nhân với một thời gian ở lại.* Với những người ngồi trong phòng chờ cũng thế.

Người ta đi đến đó như thế nào?

::: derivation der:mkn-stock (Lượng có sẵn ở một lúc bất kì) {lean="none: một phương trình tuyến tính bậc nhất, đã giải trong Tập F1"}
**Ta muốn gì.** Số $N$ ở thời điểm $t$, khi lúc đầu không có gì và $R$ không đổi.

**Bước 1. Cuốn sổ.** Ở mỗi khoảnh khắc
$$ \frac{\mathrm{d}N}{\mathrm{d}t} = R - \lambda N . $$

**Bước 2. Hãy nhìn phần còn thiếu.** Đặt $x = R/\lambda - N$ là khoảng cách đến giới hạn. Khi $N$ tăng thì $x$ giảm đi đúng bấy nhiêu, nên
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -(R - \lambda N) = -\lambda x . $$

**Bước 3. Bạn đã biết phương trình này.** Khoảng cách giảm như một mẫu đang phân rã, $x = (R/\lambda)\,\mathrm{e}^{-\lambda t}$, vì lúc đầu $x = R/\lambda$ (@law:clk-exponential).

**Bước 4. Trở lại với $N$.** Lấy giới hạn trừ đi khoảng cách:
$$ N(t) = \frac{R}{\lambda}\left(1 - \mathrm{e}^{-\lambda t}\right) . $$ {#eq:mkn-stock}

**Ta đã coi điều gì là đương nhiên.** Tốc độ $R$ không thay đổi, và ngoài phân rã, không gì lấy hạt nhân đi.

**Kiểm tra.** Ở $t = 0$, nó cho 0. Trong một thời gian ngắn, $1 - \mathrm{e}^{-\lambda t}$ gần bằng $\lambda t$, và $N = Rt$: lúc đầu chưa mất gì. Sau một thời gian dài, nó cho @eq:mkn-limit.
:::

Thứ phân rã là *khoảng cách đến giới hạn*, và nó có chu kì bán rã của nuclit. Vậy bạn không cần hàm mũ nào để nói bể đã đầy đến đâu (@fig:mkn-limit).

::: example ex:mkn-limit (Có đáng chờ thêm một chu kì bán rã không?)
*Câu hỏi.* Sau một, hai, ba và bốn chu kì bán rã thì đã có phần nào của giới hạn?

*Hãy đoán trước.* Sau một chu kì bán rã thì một nửa, vậy sau hai chu kì thì tất cả chăng?

*Cách làm.* Sau một chu kì bán rã, khoảng cách còn một nửa, vậy lượng có sẵn là 50 phần trăm. Sau hai chu kì, khoảng cách còn một phần tư: 75 phần trăm. Sau ba chu kì còn một phần tám: 87,5 phần trăm. Sau bốn chu kì là 93,75 phần trăm.

*Nhìn lại.* Chu kì bán rã thứ nhất đem lại 50 phần trăm, chu kì thứ tư đem lại 6. Sau bảy chu kì đã có 99 phần trăm, và toàn bộ thời gian còn lại chỉ đem thêm một phần trăm.
:::

::: figure fig:mkn-limit {fig=p10-10-up-to-the-limit width=1 interactive=up-to-the-limit}
Lượng có sẵn theo thời gian, tính bằng chu kì bán rã, với tốc độ tạo ra đều đặn. Đường nét đứt là lượng sẽ có nếu không gì phân rã. Trên trang web, bạn có thể di chuyển thời gian và xem hai dòng. Một mô hình với @eq:mkn-stock.
:::

::: misconception mis:mkn-twice-as-long (Lâu gấp đôi thì được gấp đôi)
*Vì sao người ta nghĩ vậy.* Với gạch, với bánh mì và với mọi thứ để lâu được thì đúng như thế.

*Sai ở đâu* (@sec:mkn-tap-and-drain). Điều đó chỉ đúng lúc đầu, khi hầu như chưa có gì phân rã. Về sau, ngày càng nhiều hạt nhân mới chỉ để thay những hạt đã mất.

*Một phép thử.* So thời gian với chu kì bán rã. Dưới một phần mười chu kì, thời gian gấp đôi cho lượng gần gấp đôi. Trên năm chu kì, thời gian gấp đôi không cho thêm gì mà bạn thấy được.
:::

::: check chk:mkn-longer-or-not
@fig:mkn-check-longer cho thấy việc làm đầy của hai nuclit P và S. Cả hai được tạo ra với cùng một tốc độ. Chu kì bán rã của P là 2 giờ, của S là 20 giờ.

1. Sau mười giờ, với nuclit nào thì đáng chờ thêm mười giờ nữa?
2. Cuối cùng nuclit nào có nhiều hơn, và gấp mấy lần?
3. Cuối cùng nuclit nào có nhiều phân rã mỗi giây hơn?
:::

::: figure fig:mkn-check-longer {fig=p10-10-check-longer-or-not width=1}
Dùng cho @chk:mkn-longer-or-not. Các con số là tự nghĩ ra.
:::

## Sáu mươi tấn không ai làm ra {#sec:mkn-sixty-tonnes}

Bây giờ đến bầu trời. Carbon-14 có chu kì bán rã 5700 năm [@iaealivechart2026], vậy thời gian sống trung bình của nó là 8220 năm. Bầu trời đã làm việc này lâu hơn thế nhiều. Giới hạn đã đạt đến từ rất lâu rồi.

::: example ex:mkn-stock-of-the-air (Trên Trái Đất có bao nhiêu carbon-14?)
*Câu hỏi.* Nếu mỗi giây có 2,0 hạt nhân được tạo ra ở phía trên mỗi xentimét vuông, thì trong một năm, cho cả Trái Đất, đó là bao nhiêu, và lượng có sẵn lớn bao nhiêu?

*Hãy đoán trước.* Mỗi năm hàng tấn? Hay hàng gam?

*Cách làm.* Trái Đất có $5{,}1 \times 10^{18}$ cm², vậy mỗi giây có $1{,}02 \times 10^{19}$ hạt nhân ra đời. Một năm có $3{,}156 \times 10^{7}$ s. Như vậy mỗi năm có $3{,}22 \times 10^{26}$ hạt nhân, tức 535 mol. Với 14,0 g/mol, đó là 7,5 kg.

Lượng có sẵn là dòng nhân với thời gian sống trung bình: mỗi năm 7,5 kg trong 8220 năm là 62 000 kg, tức 62 t.

*Nhìn lại.* Mỗi năm có 7,5 kg sinh ra *và* 7,5 kg phân rã. Vài chiếc xe tải chở hết được toàn bộ carbon-14 tự nhiên của thế giới, vậy mà nó có mặt trong mọi chiếc lá.
:::

Làm sao thử được một con số như thế? Libby làm việc đó bằng một phép tính. Số carbon tham gia vào sự trao đổi, trong biển, trong không khí và trong mọi thứ đang sống, là khoảng 8,5 g cho mỗi xentimét vuông của Trái Đất. Ở giới hạn, tạo ra bao nhiêu hạt nhân thì phân rã bấy nhiêu: hai hạt mỗi giây, 120 hạt mỗi phút. Chúng trải ra trong 8,5 g. Vậy một gam carbon sống phải cho $120/8{,}5$ = 14 phân rã mỗi phút. Ông đo vật chất sống từ nhiều nơi, và ông tìm thấy đúng con số ấy [@nobellibby1960].

Hãy nhìn xem những gì đã góp vào đây. Máy đếm trên cao đếm neutron, có người ước lượng carbon của biển, và một máy đếm trong phòng thí nghiệm nhìn vào gỗ. Ba điều gặp nhau trong khoảng 10 phần trăm. *Người ta đã đoán một lượng có sẵn từ một tốc độ, và nó có ở đó.*

Những mô hình mới hơn về bầu trời cho 1,64 hoặc 1,88 hạt nhân thay cho 2,0 [@wikipediacarbon142026]. Với 1,88 thì một năm đem lại 7,0 kg và lượng có sẵn là 58 t. Trong các phép tính của chương này, chúng tôi giữ con số tròn của Libby, và chúng tôi viết "khoảng". Từ đó đến nay, con người còn thêm vào lượng ấy, bằng các vụ thử bom trong không khí. Chương 14 theo dõi chuyện đó.
