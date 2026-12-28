---
title: Bài tập
source: content/P9-photochemistry/05-counting-the-photons/exercises.md
source_hash: d86f5e67
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Mọi cái bình ở đây đều ở trên giấy. Bài nào không nêu nguồn thì các con số là tự nghĩ ra. Không bài nào yêu cầu bạn chiếu sáng thứ gì.

Những con số có ích: một mol photon có $119\,627\ \mathrm{kJ\,nm/mol}$ chia cho bước sóng. Phần ánh sáng bị hấp thụ là $1 - 10^{-A}$.

## Những bước đầu tiên

::: exercise exr:qyd-photons-taken {level=1 kind=computation}
Mỗi phút, một ngọn đèn chiếu 8,0 µmol photon 450 nm vào một cuvette. Dung dịch trong đó có độ hấp thụ 0,30.

1. Mỗi phút có bao nhiêu photon bị hấp thụ?
2. Ánh sáng đi qua lại đi vào một cuvette thứ hai có cùng dung dịch ấy. Ở đó bao nhiêu photon bị hấp thụ?
3. Hai cuvette được đổ chung vào một cái dày gấp đôi. Nó nhận bao nhiêu photon? So với hai câu trả lời đầu của bạn.
4. Hiệu suất của sản phẩm là 0,40. Trong mười phút, cuvette thứ nhất làm ra bao nhiêu sản phẩm?
:::

::: exercise exr:qyd-read-two-slopes {level=1 kind=computation views=true}
**Hai chất màu và một chỗ cong.** Trong @fig:qyd-problem-slopes, chất chuẩn có hiệu suất 0,80. Cả ba chất màu ở trong cùng một dung môi.

1. Tìm hiệu suất của chất màu X.
2. Các điểm của chất màu Y cong đi. Bạn tin điểm nào nhất? Từ điểm ấy bạn được hiệu suất bao nhiêu?
3. Với điểm cuối của Y, hãy nói bạn sẽ *thấy* gì, các *phân tử* làm gì, và điều đó làm gì với *phân số*.
4. Dung dịch đậm nhất có $A = 0{,}04$. Phần nào của ánh sáng đi qua nó mà không được dùng?
:::

::: figure fig:qyd-problem-slopes {fig=p9-05-problem-two-slopes width=0.95}
Cho @exr:qyd-read-two-slopes. Các số đếm tự nghĩ ra cho ba chất màu ở bốn nồng độ.
:::

::: exercise exr:qyd-which-word {level=1 kind=context}
Với mỗi câu, hãy nói điều gì thiếu hoặc sai, và vì thế có thể xảy ra chuyện gì.

1. "Ở 365 nm, hiệu suất của P là 0,30 ± 0,01."
2. "Trong số photon từ đèn của chúng tôi, 12 phần trăm cho một phân tử sản phẩm."
3. "Chất màu có hiệu suất 0,90, đo so với fluorescein."
4. "Ở 254 nm, hiệu suất của sự phân huỷ A là 1,3 ± 0,1. Nó được đo năm 1968 so với chất đếm sắt có 1,25."
:::

::: exercise exr:qyd-three-percent {level=1 kind=computation}
Một hiệu suất được đo bằng hai độ dốc so với một chất chuẩn. Kết quả là 0,42. Chất chuẩn có độ không đảm bảo 3,0 phần trăm, một độ dốc có 1,5 và độ dốc kia có 1,0 phần trăm.

1. Độ không đảm bảo của kết quả là bao nhiêu, tính bằng phần trăm và bằng con số?
2. Bạn đo lại các độ dốc cho đến khi độ không đảm bảo của chúng nhỏ đến mức không đáng kể. Còn lại bao nhiêu?
3. Thay vào đó, bạn tìm được một chất chuẩn có độ không đảm bảo 1,0 phần trăm. Bây giờ bạn được bao nhiêu?
4. Bạn sẽ dành tuần làm việc tới cho việc gì?
:::

## Hai ý cùng một lúc

::: exercise exr:qyd-yield-to-energy {level=2 kind=derivation}
**Từ đầu người đến năng lượng.** Mỗi mol sự kiện trữ năng lượng $\Delta E$, và hiệu suất là $\Phi$.

1. Dẫn ra hiệu suất năng lượng cho ánh sáng có bước sóng $\lambda$. Khi $\lambda$ tăng thì nó đi theo chiều nào?
2. Ở bước sóng nào thì hiệu suất năng lượng lớn bằng hiệu suất lượng tử? Hãy tính cho $\Delta E = 90$ kJ/mol. Với loại ánh sáng này thì chuyện gì xảy ra với phần lớn các phân tử?
3. Hiệu suất lượng tử là 0,60 cho ánh sáng 365 nm và cho ánh sáng 550 nm. Tính cả hai hiệu suất năng lượng.
4. Một ngọn đèn cho số photon 365 nm bằng số photon 550 nm, và tất cả bị hấp thụ. Bây giờ hiệu suất năng lượng là bao nhiêu? Vì sao nó không phải là trung bình của hai con số của bạn?
:::

::: exercise exr:qyd-chain-of-references {level=2 kind=data}
**Áo khoác trên móc.** @fig:qyd-problem-hooks cho thấy bốn hiệu suất cũ treo vào nhau thế nào. R được đo so với chất đếm sắt ở 254 nm có 1,25. X được đo so với R, và Y so với X. Một phòng thí nghiệm khác đo Y bằng một đầu dò, không dùng chất chuẩn.

1. Cập nhật R, X và Y theo 1,39.
2. Con số nào vẫn như cũ?
3. Chuyện gì xảy ra với tỉ số của X và Y?
4. Chất đếm có độ không đảm bảo 1,4 phần trăm, và mỗi bước của chuỗi thêm 2 phần trăm của riêng nó. Độ không đảm bảo của Y là bao nhiêu?
5. Đầu dò khớp với giá trị cũ của Y hay với giá trị mới?
:::

::: figure fig:qyd-problem-hooks {fig=p9-05-problem-chain-of-references width=1}
Cho @exr:qyd-chain-of-references. Mỗi mũi tên mang tỉ số đã đo. Mọi con số là tự nghĩ ra, trừ 1,25.
:::

::: exercise exr:qyd-count-the-fates {level=2 kind=computation}
**Đếm các số phận.** Một phân tử ở trạng thái kích thích thứ nhất phát sáng với hiệu suất 0,20 và lật spin với hiệu suất 0,70. Trong các phân tử đã lật spin, một nửa phản ứng.

1. Phần nào mất năng lượng dưới dạng nhiệt trước khi có chuyện gì khác xảy ra?
2. Hiệu suất của phản ứng là bao nhiêu?
3. Một cái bình nhận 2,0 mmol photon. Bao nhiêu phân tử phát sáng, bao nhiêu lật spin và bao nhiêu phản ứng?
4. Có người cộng ba hiệu suất 0,20; 0,70 và hiệu suất ở câu 2, và được nhiều hơn một. Có định luật nào bị phá vỡ không?
:::

::: exercise exr:qyd-product-takes-light {level=2 kind=derivation}
**Đường cong của Mục 5.** Cái bình nhận toàn bộ ánh sáng. Sản phẩm nhận ánh sáng mạnh gấp $\varepsilon$ lần chất đầu. Phần $x$ của chất đã phản ứng, và hiệu suất đúng là $\Phi$.

1. Chứng tỏ rằng chất đầu nhận phần $\dfrac{1-x}{1-x+\varepsilon x}$ của các photon.
2. Lấy $\varepsilon = 1$. Để đến được $x$ thì cần bao nhiêu photon cho mỗi phân tử có lúc đầu? Bạn sẽ báo cáo hiệu suất bao nhiêu?
3. Làm cho $\varepsilon$ bất kì. Thử kết quả của bạn với @fig:qyd-product-in-the-way ở $x = 0{,}3$.
4. Chứng tỏ rằng với $x$ nhỏ, hiệu suất được báo cáo vào khoảng $\Phi\,(1 - \varepsilon x/2)$. Với $\varepsilon = 2$, bạn được đi xa đến đâu nếu sai số phải ở dưới 2 phần trăm?
:::

::: exercise exr:qyd-leaf-of-paper {level=2 kind=estimation}
**Một tờ giấy dưới nắng.** Một tờ giấy nằm một giờ trong ánh sáng mạnh. Nó có kích thước 210 mm × 297 mm và nặng 5 g.

1. Lấy 400 W cho mỗi mét vuông và coi tất cả là ánh sáng 550 nm. Bao nhiêu mol photon rọi lên tờ giấy?
2. Giấy phần lớn là cellulose, một chuỗi các đơn vị glucose, mỗi đơn vị 162 g/mol. Bao nhiêu photon rọi tới cho mỗi đơn vị?
3. Giả sử một phần mười số photon bị hấp thụ, và sau giờ ấy một trong một nghìn đơn vị đã biến đổi. Khi ấy hiệu suất là bao nhiêu?
4. Trong các con số của bạn, con số nào yếu nhất?
:::

::: exercise exr:qyd-check-a-sentence {level=2 kind=context}
**Kiểm tra một câu.** "Chất xúc tác mới của chúng tôi có hiệu suất lượng tử 200 phần trăm, nên nó làm ra năng lượng gấp đôi phần nó lấy từ ánh sáng."

1. Phần nào của câu này có thể đúng? Hãy nêu một cách làm cho điều đó xảy ra.
2. Phần nào không suy ra được?
3. Bạn sẽ hỏi hai con số nào để tính hiệu suất năng lượng?
4. Viết lại câu ấy cho ngắn và đúng.
:::

## Mỗi bài một buổi tối

::: exercise exr:qyd-which-scale {level=3 kind=data}
**Thang đo được phép.** Hãy dùng bảng ở @sec:qyd-shape-and-height.

1. Một gốc acetyl nguyên chỉ xuất hiện nhiều nhất một lần cho mỗi photon. Tính hiệu suất lớn nhất ở 248 nm mà 302, 305,5 và 308 nm cho phép.
2. Có người nói: "Thang đo là 0,45, và chỉ dãy số ở 302 nm là hỏng." Hãy thử điều này với các màu khác.
3. Giả sử một phòng thí nghiệm tìm được 0,95 ± 0,05 cho acetyl ở 302 nm, so với một chất chuẩn khác chứ không so với 248 nm. (Con số này là tự nghĩ ra.) Từ đó suy ra bao nhiêu cho 248 nm, và chắc đến đâu?
4. Số đếm methyl ở Mục 1 cho 1,42 ± 0,15 cho mỗi photon ở 248 nm. Nó cho phép những hiệu suất acetyl nào? Chúng có gặp câu trả lời của bạn ở câu 3 không?
5. Nêu hai phép đo giúp giải quyết chuyện này.
:::

::: exercise exr:qyd-chain-or-not {level=3 kind=data views=true}
**Hai phản ứng, một ngọn đèn.** @fig:qyd-problem-chain cho thấy sản phẩm của hai phản ứng ở năm độ mạnh của ánh sáng. Số photon bị hấp thụ là 1, 2, 4, 9 và 16 nmol trong một giây. Phản ứng A cho 0,60; 1,2; 2,4; 5,4 và 9,6 nmol/s sản phẩm. Phản ứng B cho 200, 283, 400, 600 và 800 nmol/s.

1. Tính hiệu suất của mỗi phản ứng ở mỗi độ mạnh.
2. Phản ứng nào là một dây chuyền? Nêu hai lí do.
3. Tìm một định luật cho tốc độ của B. Bạn dự đoán gì cho 25 nmol/s photon?
4. Kể câu chuyện của B theo ba góc nhìn: người vặn đèn sáng lên thấy gì, các hạt mang làm gì, và phương trình nói gì.
5. Có người báo cáo "hiệu suất của B là 100". Còn thiếu gì?
:::

::: figure fig:qyd-problem-chain {fig=p9-05-problem-chain-or-not width=1}
Cho @exr:qyd-chain-or-not. Các tốc độ tự nghĩ ra. Trên cả hai trục, những bước bằng nhau là những hệ số bằng nhau.
:::

::: exercise exr:qyd-white-ball {level=3 kind=context}
**Một hiệu suất không cần chất chuẩn.** Một chất màu nằm trong một quả cầu rỗng màu trắng, và một đầu dò đếm mọi photon ra được. Khi quả cầu để trống, nó đếm 10 000 photon của đèn. Khi có chất màu, nó đếm 7600 photon của đèn và 1800 photon của sự phát sáng.

1. Hiệu suất là bao nhiêu?
2. Vì sao không cần độ hấp thụ?
3. Về sau người ta thấy rằng đầu dò chỉ thấy 80 trong 100 photon của sự phát sáng, và thấy mọi photon của đèn. Hãy sửa hiệu suất.
4. Chất màu có thể nhận lại ánh sáng do chính nó phát ra. Điều này làm kết quả lệch theo chiều nào, và có thể làm gì?
5. Phương pháp này có thật sự không cần chuẩn nào không? Bảo vệ câu trả lời của bạn bằng hai câu.
:::

::: exercise exr:qyd-length-of-a-chain {level=3 kind=estimation}
**Dây chuyền dài đến đâu?** Trong một phản ứng dây chuyền tự nghĩ ra, cứ mỗi photon bị hấp thụ có 50 000 phân tử sản phẩm. Một photon làm vỡ một phân tử với hiệu suất 0,80, và mỗi mảnh trong hai mảnh khởi đầu một dây chuyền.

1. Trung bình một dây chuyền chạy bao nhiêu vòng?
2. Một vòng mất khoảng một micrô giây. Một dây chuyền sống bao lâu?
3. Ánh sáng mạnh lên bốn lần, và các dây chuyền kết thúc từng cặp. Còn lại bao nhiêu vòng?
4. Có người chỉ tìm được 500 phân tử cho mỗi photon trong một cái bình cũ. Bạn nghĩ ngay đến cách giải thích nào?
:::

::: exercise exr:qyd-ten-yields {level=3 kind=derivation}
**Mười hiệu suất và một chất chuẩn.** Mười hiệu suất được đo so với cùng một chất chuẩn, mỗi cái là một tỉ số $r_i$, nên $\Phi_i = \Phi_\mathrm{ref}\,r_i$. Chất chuẩn có độ không đảm bảo 5 phần trăm, và mỗi tỉ số có 1 phần trăm.

1. Chứng tỏ rằng tỉ số của hai hiệu suất không chứa chất chuẩn.
2. Hai trong các hiệu suất là 0,42 và 0,40. Độ không đảm bảo của hiệu hai số này là bao nhiêu nếu chất chuẩn không thể sai? Sai số của chất chuẩn thêm gì vào đó?
3. Một người đọc lấy 5,1 phần trăm cho mỗi số và coi hai số là độc lập. Người ấy kết luận gì, và vì sao kết luận ấy sai?
4. Trung bình của cả mười có độ không đảm bảo nhỏ hơn từng số không?
5. Một bài báo nên ghi các độ không đảm bảo thế nào để không ai rơi vào cái bẫy này?
:::
