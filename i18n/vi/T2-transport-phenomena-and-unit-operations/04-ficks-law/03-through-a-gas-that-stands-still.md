---
title: Xuyên qua một chất khí đứng yên
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/03-through-a-gas-that-stands-still.md
source_hash: cb5463d9
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mục trước, hơi nước leo lên qua không khí trong cốc, và chúng ta đã quên mất không khí. Như thế là hơi dễ dãi. Hơi nước có độ dốc, vậy không khí cũng phải có độ dốc.

## Không khí cũng có độ dốc {#sec:mfx-air-has-a-slope}

Ở mọi độ cao, khối khí có cùng một áp suất. Vậy phân tử hơi nước và phân tử không khí cộng lại có cùng một nồng độ $c_\mathrm{t}$ ở mọi chỗ. Ở 20 °C, nó là 41,6 mol/m³. Chỗ nào nhiều hơi nước hơn thì chỗ ấy ít không khí hơn (@fig:mfx-air-stands-still).

Sát mặt nước, 2,3 phần trăm phân tử là hơi nước và 97,7 phần trăm là không khí. Ở miệng cốc là 1,2 và 98,8 phần trăm. Vậy không khí có độ dốc của riêng nó, hướng xuống dưới. Theo định luật Fick, giây nào cũng có không khí đi xuống phía mặt nước.

Nhưng nước không nhận nó. Ở đó không có chút không khí nào biến mất. Sau vài phút thì tính chung lại, không khí chẳng đi xuống mà cũng chẳng đi lên. Làm sao một chất khí có độ dốc mà lại không có mật độ dòng?

::: figure fig:mfx-air-stands-still {fig=t2-04-air-stands-still width=1}
Không khí trong cốc. Nó tự đi xuống theo độ dốc của mình, và dòng chậm hướng lên mang nó trở lại. Hai phần bằng nhau, nên mật độ dòng toàn phần của không khí bằng không. Hơi nước thì vừa được mang đi vừa tự đi, cả hai theo cùng một hướng.
:::

Phải có thứ gì đó mang không khí trở lên. Đó là một dòng chậm của cả khối khí, đi ra xa mặt nước. Hơi nước rời mặt nước thì cần chỗ, và nó đẩy phần khí ở phía trước. Dòng này mang tên một nhà vật lí ở Vienna: **dòng Stefan**. Nó chậm. Trong cốc của chúng ta, nó đi với $u = J/c_\mathrm{t} = 2{,}3\times10^{-4}/41{,}6 = 5{,}5\times10^{-6}$ m/s, tức là nửa mét một ngày. Nó nhanh vừa đủ để giữ không khí ở nguyên chỗ.

Hãy nhìn lại hơi nước. Bây giờ nó đi được bằng *hai* cách. Nó tự đi xuống dốc, và dòng khí còn mang nó theo. Vậy lượng đi ra nhiều hơn một chút so với điều định luật đơn giản nói.

## Nhiều hơn bao nhiêu? {#sec:mfx-drift}

Hãy viết $y$ cho phần mol của hơi nước trong khối khí, vậy $c = c_\mathrm{t}\,y$. Sát mặt nước nó là $y_1$, ở miệng cốc là $y_2$.

::: theorem thm:mfx-stefan (Xuyên qua một chất khí đứng yên) {lean="none: một cân bằng trên mô hình có hai chất khí, không phải một mệnh đề thuần tuý toán học"}
Một chất khí đi qua một màng dày $L$, và trong màng ấy chất khí thứ hai có mật độ dòng toàn phần bằng không. Áp suất và nhiệt độ như nhau ở mọi chỗ. Khi ấy mật độ dòng của chất khí thứ nhất là
$$ J = \frac{D\,c_\mathrm{t}}{L}\,\ln\frac{1-y_2}{1-y_1} . $$ {#eq:mfx-stefan}
:::

::: derivation der:mfx-stefan (Logarit từ đâu ra) {for=thm:mfx-stefan lean="none: các bước là những cân bằng của một mô hình"}
1. *Dòng của cả khối khí.* Tính chung lại, chỉ có hơi nước đi qua một mặt. Vậy cả khối khí có mật độ dòng $c_\mathrm{t}u = J$.
2. *Định luật đầy đủ.* Từ @eq:mfx-fick-full cho hơi nước, với $c\,u = c_\mathrm{t}\,y\,u = yJ$:
$$ J = yJ - D\,c_\mathrm{t}\,\frac{\mathrm{d}y}{\mathrm{d}x} . $$
3. *Gom $J$ lại.* Suy ra $J\,(1 - y) = -D\,c_\mathrm{t}\,\mathrm{d}y/\mathrm{d}x$. Đang ở trạng thái dừng, nên $J$ như nhau ở mọi độ cao. Chỗ nào nhiều hơi nước thì $1 - y$ nhỏ và độ dốc thoải. Ở đó dòng khí làm phần lớn công việc.
4. *Cộng qua cả màng.* Đưa mọi $y$ về một vế:
$$ J\,\mathrm{d}x = -D\,c_\mathrm{t}\,\frac{\mathrm{d}y}{1-y} . $$
Diện tích dưới đường $1/(1-y)$ từ $y_2$ đến $y_1$ là $\ln\frac{1-y_2}{1-y_1}$. Ở vế trái, tổng là $JL$.
:::

*Hãy thử hai đầu.* Nếu hai giá trị $y$ bằng nhau thì logarit bằng không, và chẳng có gì đi cả. Nếu cả hai đều nhỏ thì $\ln(1-y)$ gần bằng $-y$, và bạn được $J = D\,c_\mathrm{t}(y_1-y_2)/L$. Đó là màng của @eq:mfx-film. Vậy định luật đơn giản không sai. Nó là trường hợp hơi nước loãng.

::: figure fig:mfx-straight-and-bent-profile {fig=t2-04-straight-and-bent-profile width=1}
Phần của hơi nước trong màng, cho nước 20 °C và nước 80 °C dưới không khí khô. Ở 20 °C bạn thấy một đường thẳng. Ở 80 °C, đường ấy cong: thoải ở gần mặt nước, nơi dòng khí mang được nhiều, và dốc ở miệng cốc, nơi hơi nước phải tự đi. Do tính ra.
:::

## Khi nào thì dòng trôi đáng kể? {#sec:mfx-when-it-counts}

Hãy chia mật độ dòng đầy đủ cho mật độ dòng đơn giản. *Hệ số trôi* này là
$$ \frac{\ln\frac{1-y_2}{1-y_1}}{y_1 - y_2} . $$

::: example ex:mfx-drift (Nước ấm dưới không khí khô)
*Câu hỏi.* Nước ở nhiều nhiệt độ khác nhau đứng dưới không khí khô, vậy $y_2 = 0$. Hệ số trôi là bao nhiêu? Các áp suất hơi lấy từ bảng nước và hơi nước ở Tập T1 [@iapws2012]. Ở 60 °C là 19,95 kPa, vậy $y_1 = 19{,}95/101{,}3 = 0{,}197$, và hệ số là $-\ln(1-0{,}197)/0{,}197 = 1{,}11$.

| Nước ở | 20 °C | 40 °C | 60 °C | 80 °C | 90 °C | 95 °C |
| -------- | ---: | ---: | ---: | ---: | ---: | ---: |
| phần của hơi nước $y_1$ | 0,023 | 0,073 | 0,197 | 0,468 | 0,693 | 0,835 |
| hệ số trôi | 1,01 | 1,04 | 1,11 | 1,35 | 1,70 | 2,16 |

*Nhìn lại.* Ở nhiệt độ phòng, dòng trôi thêm vào một phần trăm. Không cái cân nhà bếp nào thấy được. Ở 80 °C, nó thêm một phần ba. Gần điểm sôi, hệ số tăng mãi không có giới hạn.
:::

::: figure fig:mfx-drift-factor {fig=t2-04-drift-factor width=1 interactive=mfx-drift-factor}
Hệ số trôi cho nước dưới không khí khô, theo nhiệt độ. Trên màn hình, hai thanh trượt chỉnh nhiệt độ và độ ẩm của phòng, và đường phân bố đổi theo.
:::

Có một quy tắc để tính nhẩm. Khi các phần nhỏ, hệ số là khoảng $1 + \tfrac12(y_1 + y_2)$. Dòng trôi thêm vào *một nửa của tổng hai phần ấy*. Với cốc của chúng ta là $\tfrac12(0{,}023 + 0{,}012)$, chưa đến 2 phần trăm. Nếu hơi nước chiếm chưa đến một phần mười khối khí thì định luật ngắn đúng đến khoảng 5 phần trăm.

Ở 100 °C, dưới không khí có cùng áp suất, thì sao? Khi ấy $y_1 = 1$ và logarit không có giá trị. Ở bề mặt không còn không khí để giữ hơi nước lại. Cái màng đã mất, và hơi nước tuôn ra nhanh đúng bằng mức nhiệt tạo ra nó. Đó là sự sôi (@sec:vap-boiling). Dưới điểm ấy, sự bay hơi lúc nào cũng diễn ra, và không khí quyết định nó nhanh hay chậm. Ở điểm sôi thì nhiệt quyết định.

::: figure fig:mfx-loss-against-depth {fig=t2-04-loss-against-depth width=1}
Lượng nước mà một cái cốc có miệng 35 cm² mất trong một ngày ở 20 °C, theo độ sâu của mặt nước dưới miệng cốc, cho ba độ ẩm của phòng. Tính có cả dòng trôi.
:::

Dùng hằng ngày thì @fig:mfx-loss-against-depth là đủ. Cả ba đường cong đều tỉ lệ với một chia cho độ sâu. Độ ẩm của phòng đẩy chúng lên hay xuống, còn dòng trôi thì gần như không thấy.

## Một cái ống ở Vienna {#sec:mfx-history}

::: figure fig:mfx-history-stefan {fig=t2-04-history-stefan width=1}
Một cái ống hẹp, một chất lỏng ở đáy, và một chất khí thổi ngang miệng ống. Mực chất lỏng hạ xuống, và từ tốc độ của nó bạn tính được hệ số khuếch tán. Vẽ theo một bài mô tả, không theo hình cũ.
:::

Josef Stefan sinh năm 1835 và làm việc ở Vienna. Người ta biết đến ông nhờ định luật về nhiệt mà một vật nóng sáng phát ra. Ông còn nghiên cứu chất lỏng bay hơi thế nào, và dòng chậm kia mang tên ông [@wikipediajosefstefan2026]. Năm 1874, ông dùng một cái ống cho việc này (@fig:mfx-history-stefan). Một chất lỏng dễ bay hơi đứng ở đáy một cái ống hẹp dựng thẳng, và một chất khí chảy ngang miệng ống. Người ta đo xem mực chất lỏng hạ nhanh bao nhiêu. Rồi @eq:mfx-stefan, đọc ngược lại, cho ra $D$. Đến nay loại ống như thế vẫn được dùng [@wikipediastefantube2026].

Mẹo này rất hay. Một chuyện không ai nhìn thấy, là các phân tử đi trong chất khí, trở thành một độ dài đọc được trên thước. Thí nghiệm ở nhà của chương này cũng làm như vậy, với hai cái cốc và một cái cân.

::: check chk:through-a-gas-that-stands-still
1. Trong cốc, không khí có độ dốc, mà mật độ dòng toàn phần của nó bằng không. Hai phần nào triệt tiêu nhau?
2. Dòng trôi làm mật độ dòng của hơi nước thay đổi theo hướng nào, và vì sao?
3. Nước 40 °C đứng dưới căn phòng có $y_2 = 0{,}012$. Hãy ước lượng hệ số trôi bằng quy tắc tính nhẩm.
4. Hai chất khí A và B đổi chỗ cho nhau qua một màng, và bao nhiêu phân tử A đi lên thì có bấy nhiêu phân tử B đi xuống. $u$ bằng bao nhiêu, và định luật nào đúng ở đây?
:::
