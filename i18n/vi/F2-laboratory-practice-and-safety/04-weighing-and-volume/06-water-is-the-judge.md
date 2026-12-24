---
title: Nước làm quan toà
source: content/F2-laboratory-practice-and-safety/04-weighing-and-volume/06-water-is-the-judge.md
source_hash: 8cc516a0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một khu chợ có cái cân, và lâu lâu lại có người thanh tra đến, mang theo một quả cân trong hộp. Chị đặt quả cân lên. Nếu số hiện không đúng với con số khắc trên quả cân thì cái cân phải đi. Chị không tranh cãi với cái cân. Chị đã mang theo một thứ đúng.

Với thể tích, bạn có một thứ như thế ngay trong bếp. Đó là nước. Khối lượng của một mililít nước đã được biết rõ hơn mức bạn sẽ cần đến trong đời, và cái cân là dụng cụ tốt nhất trong phòng. Vì vậy bạn không phải tin vào một cái vạch trên thuỷ tinh. Bạn cân thứ mà nó cho ra.

## Phép thử {#sec:wei-water-test}

Lấy một pipette 25 mL. Nó có cho ra 25 mL không? @fig:wei-water-on-the-pan cho thấy phép thử.

::: figure fig:wei-water-on-the-pan {fig=f2-04-water-on-the-pan width=1}
Phép thử một pipette. Cân chiếc cốc khô, cho pipette chảy hết vào cốc, rồi cân lại chiếc cốc.
:::

Cân hiện 48,20 g với chiếc cốc khô và 73,13 g khi có nước, vậy 24,93 g đã ra khỏi pipette. Muốn đi từ gam sang mililít, bạn cần [khối lượng riêng]{.idx} của nước, và nó phụ thuộc một chút vào nhiệt độ. Vì thế có một nhiệt kế đứng trong nước. @fig:wei-density cho thấy đường cong.

::: figure fig:wei-density {fig=f2-04-density-of-water width=0.8}
Khối lượng riêng của nước. Nó lớn nhất ở 4 °C, và trong một căn phòng ấm thì cứ thêm một độ nó lại giảm khoảng 0,00025 g/mL. Tính từ công thức trong [@lembeck1974].
:::

Ở 22 °C, một mililít có khối lượng 0,99777 g. Vậy thể tích là
$$ V = \frac{\qty{24.93}{g}}{\qty{0.99777}{g/mL}} = \qty{24.99}{mL}. $$

Nếu bạn quên cái nhiệt kế thì sai bao nhiêu? Từ 20 °C đến 25 °C, khối lượng riêng thay đổi 0,12 phần trăm. Với một cái ca thì chẳng ai để ý. Với một pipette 25 mL thì đó là 0,03 mL, bằng cả mức sai mà nhà sản xuất được phép cho cả cái pipette. Một chiếc cốc để hở còn mất nước vào không khí trong lúc bạn đi tìm cây bút. Vì vậy, phép thử phải làm nhanh, hoặc phải đậy nắp cốc.

## Không khí cũng đẩy {#sec:wei-buoyancy}

Còn một chuyện nữa, và nó hơi lạ. Bạn biết rằng một quả bóng dìm dưới nước thì bị đẩy lên. Chúng ta sống dưới đáy một biển không khí, và không khí cũng làm như thế. Nó đẩy lên mọi thứ chiếm chỗ, và lực đẩy bằng trọng lượng của phần không khí đã phải nhường chỗ.

Với 100 g nước thì chừng ấy là bao nhiêu? Nước chiếm 100 mL. Một mililít không khí nặng 0,0012 g, nên 0,120 g không khí đã phải đi chỗ khác, và nước có vẻ nhẹ đi chừng ấy. Nhưng cái cân đã được chỉnh bằng những quả cân thép, mà thép cũng bị đẩy lên. Một quả cân thép 100 g chỉ chiếm 12,5 mL, vì thép có khối lượng riêng khoảng 8 g/mL. Nó đẩy đi 0,015 g không khí. @fig:wei-air-pushes cho thấy cả hai. Cái còn lại là hiệu: cứ 100 g nước thì cân hiện thiếu 0,105 g.

::: figure fig:wei-air-pushes {fig=f2-04-air-pushes-too width=0.8}
100 g nước và 100 g thép trên một cái cân đòn, vẽ cùng một tỉ lệ. Không khí nâng nước nhiều hơn, vì nước chiếm nhiều chỗ hơn. Độ nghiêng vẽ lớn hơn thật rất nhiều.
:::

Vậy cái cân chịu hai lực đẩy không bằng nhau. Một vật có khối lượng $m$ và khối lượng riêng $\rho$ đè xuống như $m\,(1 - \rho_\text{kk}/\rho)$, với chữ kk là không khí. Khi người ta chỉnh cân bằng thép cho đúng số hiện ấy, thứ đè lên đĩa cân là $m_\text{hiện}\,(1 - \rho_\text{kk}/\rho_\text{thép})$. Cho hai lượng ấy bằng nhau, bạn có định luật.

::: law law:wei-buoyancy (Lực đẩy của không khí) {lean="none: một định luật của cơ học, cách suy ra có trong bài"}
Một cái cân đã chỉnh bằng quả cân thép hiện quá ít với những vật nhẹ hơn thép khi so cùng thể tích. Nếu vật có khối lượng riêng $\rho$, thép có $\rho_\text{thép}$ và không khí có $\rho_\text{kk}$ thì khối lượng thật là
$$ m = m_\text{hiện}\,\frac{1 - \rho_\text{kk}/\rho_\text{thép}}{1 - \rho_\text{kk}/\rho}. $$ {#eq:wei-buoyancy}
Đó là phép **hiệu chỉnh lực đẩy của không khí**.
:::

| khối lượng riêng của vật, g/mL | ví dụ | hiện thiếu |
|---|---|---|
| 0,8 | một dung môi nhẹ | 0,135 % |
| 1,0 | nước | 0,105 % |
| 2,0 | nhiều loại muối | 0,045 % |
| 8,0 | thép | 0 |

Một cái cân có bước số 0,1 g sẽ không cho bạn thấy điều này. Một cái cân có bước số 0,1 mg thì lần nào cũng cho thấy. Và khi thử một pipette tốt thì phải tính cả nó vào.

::: example ex:wei-pipette-check (Pipette này có tốt không?)
Pipette cho ra 24,93 g nước ở 22 °C. Nước nặng hơn số hiện 0,105 phần trăm, nên khối lượng của nó là $1{,}00105 \times \qty{24.93}{g} = \qty{24.956}{g}$. Thể tích là
$$ V = \frac{\qty{24.956}{g}}{\qty{0.99777}{g/mL}} = \qty{25.01}{mL}. $$
Cái vạch nói 25,00 mL, và danh sách năm 1959 cho phép sai 0,03 mL [@hughes1959]. Pipette đã qua được phép thử. Một lần thử thì chưa phải là lời phán quyết, nên hãy làm ba lần. Độ phân tán của ba lần còn cho biết chính tay bạn vững đến đâu.
:::

Bản thân phép tính có đúng không? Chúng tôi đã thử nó với một trường hợp mà người khác đã giải. Phòng thí nghiệm quốc gia của Hoa Kỳ mô tả phép thử một burette: 9,966 g nước ở 23,4 °C, và các bảng của họ cho 10,001 mL [@hughes1959]. Với @eq:wei-buoyancy và khối lượng riêng ở 23,4 °C, bạn được 10,002 mL. Chữ số cuối khác nhau, vì chúng ta đã bỏ qua việc thuỷ tinh cũng nở ra một chút khi ấm lên.

@fig:wei-three-views nhìn phép thử theo ba cách. Vì sao một khối lượng lại phán xét được một thể tích? Vì mọi phân tử nước có khối lượng gần như nhau, và ở cùng một nhiệt độ thì chúng đứng sát nhau như nhau, trong cốc của bạn cũng như trong cốc của người thanh tra.

::: figure fig:wei-three-views {fig=f2-04-three-views-water width=1}
Một phép thử theo ba cách nhìn. Cái cân đếm phân tử, còn khối lượng riêng cho biết chúng đứng sát nhau đến đâu.
:::

## Ba nghi phạm {#sec:wei-three-suspects}

Bây giờ bạn có thể khép lại vụ án mười lần đổ nước. Danh sách ấy có hai cái sai. Nó trải ra từ 93 đến 101 g, và chỗ giữa của nó thấp hơn gần 3 g. Bạn đã nghi cái ca, con mắt và bàn tay. Làm sao tìm ra ai đã gây ra chuyện? Bạn loại một nghi phạm ra, rồi xem điều gì thay đổi. @fig:wei-suspects cho thấy bốn hàng, mỗi hàng mười lần đổ. Chúng là mô phỏng, như danh sách đầu tiên.

::: figure fig:wei-suspects {fig=f2-04-three-suspects width=1}
Bốn hàng, mỗi hàng mười lần đổ mô phỏng. Cứ xuống một hàng lại loại thêm một nghi phạm. Các tam giác đánh dấu chỗ giữa.
:::

Trước hết là con mắt. Ở hàng thứ hai, người làm quỳ xuống cho mắt ngang vạch, và có một tấm bìa phía sau ca. Các chấm xích lại gần nhau. Khoảng cách điển hình đến chỗ giữa giảm từ 2,7 g xuống 1,6 g. Vậy phần lớn độ phân tán là do con mắt. Nhưng chỗ giữa thì không nhúc nhích: trước là 97,2 g, bây giờ là 97,4 g.

Rồi đến bàn tay. Ở hàng thứ ba, người làm rót nước vào ca đến gần vạch, rồi nhỏ những giọt cuối bằng ống nhỏ giọt. Độ phân tán giảm xuống 1,0 g. Chỗ giữa vẫn đứng ở 97,4 g.

Còn lại cái ca. Ở hàng cuối, một bình định mức thay chỗ cho nó, và cả mười chấm đứng ở 100. Vạch của cái ca nằm sai chỗ, và lần nào cũng có vài giọt ở lại. Mắt có cẩn thận, tay có vững đến đâu cũng không sửa được chuyện đó. Mười lần đổ cũng không, mà một trăm lần cũng không. Trung bình của nhiều lần đổ thì càng lúc càng vững, ở một con số sai.

Vậy lời phán quyết là thế này. Con mắt và bàn tay gây ra độ phân tán, còn cái ca gây ra độ chệch. Hai cái sai cần hai cách chữa. Với độ phân tán, bạn làm cẩn thận hơn hoặc đọc nhiều lần hơn. Với độ chệch, bạn cần một quan toà từ bên ngoài. Chương 4 của Tập F3 chỉ nói về chuyện ấy.

Thế có nên vứt cái ca đi không? Không. Bây giờ bạn đã biết nó làm gì, vậy hãy ghi lên ca: "100 là 97,6". Một cái sai mà bạn biết thì chỉ là một con số trong phép tính. Những cái sai gây hại là những cái mà chưa ai đi tìm.

::: simulation sim:wei-pour (Một nghìn người và một cái ca) {sim=pour}
Trong chương trình này, một nghìn người thử cùng một cái ca, mỗi người đổ mười lần. Vạch của ca thấp quá 2,4 mL, và mỗi lần đổ phân tán 2,7 mL. Mỗi người lấy trung bình của mình, và kết tội cái ca nếu trung bình ấy cách 100 mL từ ba lần sai số của chính nó, $s/\sqrt{N}$, trở lên.

- Trong một nghìn người, bao nhiêu người kết tội cái ca? Trước hết hãy đoán. Sau đó chạy với con mắt ngang vạch, `-slip 1.6`, rồi so sánh.
- Những con số nào thay đổi khi dùng `-n 100`, và con số nào giữ nguyên?
- Bây giờ cái ca đúng: `-line 0`. Có ai vẫn kết tội nó không?
- Một ống tiêm 10 mL cần mười lần bơm. Mỗi lần bơm lỡ 0,1 mL, và vạch của nó cao quá 0,1 mL: `-strokes 10 -slip 0.1 -line 0.1`. Với cả một lần đổ, hai cái sai lớn bao nhiêu, và vì sao một cái lớn lên nhiều hơn hẳn cái kia?
:::

::: check chk:water-is-the-judge
1. Một pipette 10 mL cho ra 9,94 g nước ở 25 °C. Khối lượng riêng của nước là 0,9970 g/mL. Đó là thể tích bao nhiêu, nếu tính cả lực đẩy của không khí?
2. Bạn cân 5 g một loại muối trên cái cân có bước số 0,01 g. Khối lượng riêng của muối là 2,0 g/mL. Bạn có phải nghĩ đến lực đẩy của không khí không?
3. Một người bạn thử một ống đong mười lần, và được trung bình 49,1 mL với độ phân tán nhỏ, trong khi cái vạch ghi 50 mL. Bạn ấy nói: "Mình sẽ làm một trăm lần, khi đó sẽ đúng." Bạn nói gì với bạn ấy?
4. Ở hàng cuối của @fig:wei-suspects, cả mười chấm đứng ở 100. Điều đó có chứng minh rằng mười thể tích ấy bằng nhau không?
:::
