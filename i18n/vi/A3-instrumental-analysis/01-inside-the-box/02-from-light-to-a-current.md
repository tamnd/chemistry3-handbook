---
title: Từ ánh sáng đến dòng điện
source: content/A3-instrumental-analysis/01-inside-the-box/02-from-light-to-a-current.md
source_hash: 3b840208
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy theo dõi một photon của ánh sáng xanh lục. Nó đã rời cái đèn, đi qua cốc mà không gặp phân tử chất màu nào, và đã lọt qua khe. Giờ nó đập vào một miếng silicon màu xám và biến mất. Làm sao đếm được một thứ đã *biến mất*?

## Một photon, một electron {#sec:ins-one-photon}

Trong tinh thể silicon, mỗi electron nằm trong một liên kết giữa hai nguyên tử. Một photon đủ năng lượng có thể nhấc một electron ra khỏi chỗ của nó. Khi ấy electron đi lại được trong tinh thể, và chỗ trống, gọi là *lỗ trống*, cũng đi lại được. Nếu để mặc, hai thứ này sẽ sớm gặp lại nhau, và ở bên ngoài chẳng thấy gì cả. Vì thế người ta làm tinh thể sao cho bên trong có một điện trường. Điện trường kéo electron về một phía và lỗ trống về phía kia, và có một điện tích chạy qua sợi dây bên ngoài (@fig:ins-photon-electron).

::: figure fig:ins-photon-electron {fig=a3-01-one-photon-one-electron width=1}

Điều xảy ra trong một điốt quang, ở ba khoảnh khắc. Một photon đến. Nó nhấc một electron ra khỏi liên kết và để lại một lỗ trống. Điện trường tách hai thứ này ra, và một điện tích đã đi hết vòng dây bên ngoài. Đây là hình vẽ; trong một tinh thể thật dày bằng trang giấy này có khoảng bốn trăm nghìn nguyên tử xếp nối nhau.

:::

**Điốt quang** là một tinh thể được làm như thế. Nó là đầu dò trong phần lớn các máy đo của tập này, và hàng triệu cái nằm sát nhau trong máy ảnh của một chiếc điện thoại.

*Hai điện tích đã chuyển động, electron và lỗ trống. Vậy mỗi photon đưa hai điện tích vào dây ư?* Không. Electron đi một phần quãng đường, lỗ trống đi phần còn lại. Cộng lại, hai thứ này bằng một điện tích đi qua tinh thể một lần.

Không phải photon nào cũng gặp may. Có photon bị hắt lại ở bề mặt, có photon đi xuyên qua mà không gặp electron nào, và có những cặp gặp lại nhau trước khi điện trường kịp tách chúng ra. Phần photon làm được việc là *hiệu suất* của đầu dò. Ta kí hiệu nó là $q$, một con số nằm giữa 0 và 1.

::: law law:ins-one-for-one (Một electron cho một photon, hoặc không có gì) {evidence=xp:lin-photoelectric lean="none: một định luật của tự nhiên; nội dung của nó là một photon giải phóng một electron hoặc không giải phóng gì"}

Một dòng $N$ photon mỗi giây gây ra trong điốt quang dòng điện

$$ i = q\,N\,e , $$ {#eq:ins-current}

trong đó $q$ là hiệu suất của điốt ở bước sóng này, và $e = \qty{1.602e-19}{C}$ là điện tích của một electron.

:::

Định luật này nói một điều dễ bỏ qua. Dòng điện đếm photon. Nó không hỏi mỗi photon mang đến bao nhiêu năng lượng. Một photon tím mang nhiều hơn hẳn một photon đỏ, mà cũng chỉ giải phóng một electron.

::: example ex:ins-one-microwatt (Dòng điện lớn đến đâu?)

Một cái đèn yếu chiếu \qty{1.0}{\micro W} ánh sáng \qty{500}{nm} lên một điốt quang. Điốt bắt được 7 trong 10 photon. Dòng điện là bao nhiêu?

*Lời giải.* Trước hết là các photon. Một photon có năng lượng

$$ E = \frac{hc}{\lambda} = \frac{\qty{6.626e-34}{J.s} \times \qty{2.998e8}{m/s}}{\qty{500e-9}{m}} = \qty{3.97e-19}{J} . $$

Mỗi giây có \qty{1.0e-6}{J} đi tới, nên $N = \qty{1.0e-6}{}/\qty{3.97e-19}{} = \qty{2.52e12}{}$. Rồi đến dòng điện:

$$ i = \qty{0.7}{} \times \qty{2.52e12}{}\ \unit{s^{-1}} \times \qty{1.602e-19}{C} = \qty{2.8e-7}{A} = \qty{0.28}{\micro A} . $$

*Kiểm tra.* Cũng có thể tính trong một dòng. Năng lượng của photon tính bằng electronvolt là $1240/500 = 2{,}48$. Một oát sẽ cho $1/2{,}48 = \qty{0.403}{A}$ nếu không mất photon nào, và bảy phần mười của số này là \qty{0.28}{A}. Với một phần triệu oát thì là \qty{0.28}{\micro A}.

:::

Một phần tư của một phần triệu ampe là dòng điện nhỏ, nhưng không máy đo nào gặp khó khăn với nó. Điều đáng ngạc nhiên là số photon. Ánh sáng *yếu* mà mỗi giây vẫn mang đến hàng triệu triệu photon. Chừng nào còn nhiều như thế, dòng điện trông vẫn êm như nước chảy từ vòi.

## Cùng một công suất, một màu khác {#sec:ins-colour}

Bây giờ hãy giữ công suất ánh sáng ở một micrôoát và đổi màu của nó. Dòng điện sẽ ra sao?

Mỗi photon đỏ mang ít năng lượng hơn, nên phải có nhiều photon hơn. Từ \qty{400}{nm} đến \qty{700}{nm}, số photon tăng $700/400 = 1{,}75$ lần (@fig:ins-count).

::: figure fig:ins-count {fig=a3-01-count-the-photons width=1}

Số photon mỗi giây trong một micrôoát ánh sáng. Đường này thẳng và đi qua gốc, vì năng lượng của một photon là $hc/\lambda$.

:::

Rồi đến hiệu suất, và nó có tính nết riêng. Silicon trả lời từ khoảng 190 đến \qty{1100}{nm} [@wikipediaphotodiode2026]. Ở vùng tím, ánh sáng bị bắt sát bề mặt đến nỗi nhiều cặp mất đi ngay ở đó. Quá \qty{1100}{nm}, photon có quá ít năng lượng để nhấc một electron, và tinh thể trong suốt như thuỷ tinh. Ở giữa là một quả đồi rộng (@fig:ins-yield).

::: figure fig:ins-yield {fig=a3-01-yield-by-colour width=1}

Hiệu suất của một điốt theo màu. Một mô hình: hình dạng là của silicon, còn các con số do chúng tôi đặt ra cho trang này.

:::

Vì thế một cái máy không bao giờ so ánh sáng xanh lam với ánh sáng đỏ bằng dòng điện. Đèn, cách tử và đầu dò đều khác đi khi màu khác đi. Máy so *cùng một màu, khi có mẫu và khi không có mẫu*. Trong tỉ số $P/P_0$, hiệu suất đứng cả ở trên lẫn ở dưới gạch phân số và mất đi. Phần lớn các tật của đầu dò cũng mất đi theo cách ấy, nếu chúng không thay đổi giữa hai lần đọc. Hãy nhớ câu này. Một phần lớn của nghệ thuật đo là làm cho điều ta không biết tự triệt tiêu.

## Khi hầu như không có ánh sáng {#sec:ins-multiplier}

Một mẫu phát sáng yếu gửi ra một phần triệu ánh sáng của @ex:ins-one-microwatt. Khi ấy $i$ là \qty{0.28}{pA}, nhỏ hơn dòng rò của một điốt tốt. Điốt to hơn cũng không giúp được, vì nó rò nhiều hơn. Ta cần một ý khác.

Hãy bắt electron *trong chân không*, kéo nó thật mạnh, rồi cho nó lao vào một tấm kim loại. Nó làm bật ra vài electron mới. Hãy kéo chúng sang tấm tiếp theo, và mỗi electron lại làm bật ra vài electron nữa. Một ống có một dãy tấm như thế là **ống nhân quang** (@fig:ins-stairs).

::: figure fig:ins-stairs {fig=a3-01-multiplier-stairs width=1}

Một ống nhân quang. Một photon giải phóng một electron ở lớp thứ nhất, và ở mỗi tấm trong mười tấm, một electron thành bốn. Sau mười tấm có $4^{10}$ electron, khoảng một triệu. Một mô hình với các con số tròn.

:::

::: example ex:ins-million-fold (Một thành một triệu)

Ánh sáng là \qty{1.0}{pW} ở \qty{500}{nm}. Lớp thứ nhất của ống giải phóng một electron cho 2 trong 10 photon. Tiếp theo là mười tấm, và mỗi tấm biến một electron thành bốn. Dòng điện ở cuối là bao nhiêu?

*Lời giải.* Số photon bằng một phần triệu của số trong @ex:ins-one-microwatt: \qty{2.52e6}{} mỗi giây. Lớp thứ nhất giải phóng $0{,}2 \times \qty{2.52e6}{} = \qty{5.0e5}{}$ electron. Các tấm nhân lên $4^{10} = \qty{1.05e6}{}$ lần. Vậy

$$ i = \qty{5.0e5}{} \times \qty{1.05e6}{} \times \qty{1.602e-19}{C} = \qty{8.5e-8}{A} . $$

Đây là \qty{85}{nA}, và bất cứ máy đo đơn giản nào cũng đọc được. Một điốt với $q = 0{,}7$ thì chỉ cho \qty{0.00028}{nA}.

*Kiểm tra.* Ống bắt được *ít* photon hơn điốt, 2 trong 10 chứ không phải 7. Dù vậy nó vẫn thắng, vì nó nhân lên trước khi có dây hay con chip nào kịp thêm vào phần nhiễu của mình.

:::

Các ống thật nhân lên tới một trăm triệu lần. Mỗi tấm có điện thế cao hơn tấm đứng trước khoảng một trăm vôn, nên cả ống chịu khoảng một nghìn vôn [@wikipediaphotomultiplier2026]. Điện áp ấy nguy hiểm, và đó là một lí do để không ai mở cái hộp như thế. Lí do kia là để bảo vệ ống. Nếu ánh sáng ban ngày rơi vào ống khi nó đang bật, chính cơn lũ electron của nó có thể phá hỏng nó [@wikipediaphotomultiplier2026]. Vì vậy máy có ống này thì có một cửa chắn sáng đóng lại trước khi nắp mở ra.

## Tối không phải là số 0 {#sec:ins-dark}

Hãy đóng cửa chắn sáng. Không ánh sáng nào đến được đầu dò. Nó chỉ gì?

Nó không chỉ số 0 (@fig:ins-dark). Trong tinh thể, hơi ấm của căn phòng thỉnh thoảng nhấc một electron ra khỏi liên kết mà chẳng cần photon nào. Trong ống nhân quang, lớp thứ nhất đang ấm thỉnh thoảng cũng bắn ra một electron. Sợi dây không phân biệt được một electron như thế với một electron do photon giải phóng. Dòng điện chạy khi không có ánh sáng là *dòng tối*. Nó tăng theo nhiệt độ, và vì vậy những đầu dò tốt nhất được làm lạnh [@wikipediaphotomultiplier2026].

::: figure fig:ins-dark {fig=a3-01-dark-is-not-zero width=1}

Số đọc của một đầu dò trong năm phút đóng cửa chắn sáng, rồi hai phút có ánh sáng yếu. Một mô hình. Cả bậc cao thêm là của ánh sáng; phần nằm dưới nó thuộc về cái hộp.

:::

Trong hình, bạn thấy hai điều. Có một *độ cao*, và bạn trừ nó đi được. Và có một *độ run* mà bạn không trừ đi được, vì bạn không biết giây tiếp theo nó sẽ đi về phía nào. Độ cao là chuyện của @sec:ins-empty-readings. Độ run có một chương riêng, chương tiếp theo.

::: check chk:from-light-to-a-current

1. Trong @fig:ins-check-current, một cái đèn chiếu vào một điốt. Một tấm kính xám cho một nửa ánh sáng đi qua được đặt vào giữa. Dòng tối là \qty{2}{nA}, và số đọc trước đó là \qty{42}{nA}. Bây giờ đồng hồ chỉ bao nhiêu?
2. Hai cái đèn có cùng công suất. Một cái màu xanh lam, \qty{450}{nm}, và một cái màu đỏ, \qty{675}{nm}. Một điốt có cùng hiệu suất với cả hai. Đèn nào cho dòng điện lớn hơn, và lớn hơn bao nhiêu lần?
3. Một đầu dò có hiệu suất 0,5. Điều này nói gì về *một* photon?
4. Vì sao hiệu suất của đầu dò không có mặt trong độ hấp thụ?

:::

::: figure fig:ins-check-current {fig=a3-01-check-current width=0.95}

Dùng cho phần tự kiểm tra. Đồng hồ thứ hai chưa có con số.

:::
