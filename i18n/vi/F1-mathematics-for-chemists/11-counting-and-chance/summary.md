---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/11-counting-and-chance/summary.md
source_hash: 42c07836
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tế bào ở pH 7,5 có 29 ion hydrogen tự do, xê dịch chừng 5, và không ai nói được *lúc này* nó có bao nhiêu. Một mililít nước có sáu mươi triệu triệu ion, và ai cũng tin vào pH của nó. Cùng một ngẫu nhiên cai quản cả hai. @fig:cha-chapter-map có bốn công cụ đưa bạn từ cái này sang cái kia.

::: figure fig:cha-chapter-map {fig=f1-11-chapter-map width=1}
Bốn công cụ cho một số đếm do ngẫu nhiên quyết định, và câu cần hỏi với mỗi công cụ.
:::

- *Đếm số cách.* Một kết quả có xác suất lớn khi nhiều cách sắp xếp tạo ra nó. Hai dấu trên bốn chỗ có sáu cách, và vì thế vạch giữa của $\ce{CBr4}$ cao nhất.
- *Xác suất thì nhân với nhau* khi các chỗ không biết gì về nhau. Xác suất của một cách sắp xếp nhân với số cách cho chiều cao của cột.
- *Trung bình và độ phân tán.* $N$ chỗ với xác suất $p$ cho trung bình $Np$. Với những chuyện hiếm, độ phân tán là căn của trung bình, và bạn không cần biết gì thêm.
- *Lấy căn của con số bạn đã đếm*, và không bao giờ lấy căn của một tốc độ hay một phần trăm.
- *Số và tỉ lệ.* Có nhiều đồng xu hơn thì con số lệch xa một nửa hơn, còn tỉ lệ đến gần hơn. Độ lệch của tỉ lệ đi theo một chia cho căn của số đếm.
- *Những con số lớn.* Vì chúng mà áp suất và pH có giá trị rõ ràng. Dưới khoảng một micrômét, khối khí chỉ có áp suất trung bình.
- *Không có trí nhớ.* Ngẫu nhiên không trả lại gì. Phần dôi lúc đầu ở lại, và nó chìm đi.
- *Chia nhau năng lượng.* Chia đều là một cách trong vô số cách. Trong một đám đông lớn, thêm mỗi gói là nhân với cùng một thừa số, và từ đó có hàm mũ.
- *Hình chuông.* Tổng của nhiều bước nhỏ và độc lập có đường cong hình chuông, dù từng bước trông thế nào. Bề rộng của nó tăng theo căn của số bước, và vì thế đường dài tách được hai chất màu.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $\binom{N}{k} = \frac{N!}{k!\,(N-k)!}$ | @eq:cha-ways | các dấu đều như nhau |
| $P(k) = \binom{N}{k}\,p^k(1-p)^{N-k}$ | @eq:cha-binomial | các chỗ độc lập và có cùng $p$ |
| M+1 so với M: $0{,}0107\,N$ | @eq:cha-carbon | chỉ tính carbon, với tỉ lệ ¹³C thường gặp |
| $\bar k = Np$ | @eq:cha-mean | luôn đúng |
| $\sigma = \sqrt{Np(1-p)}$ | @eq:cha-spread | các chỗ độc lập |
| $\sigma = \sqrt{\bar k}$, tỉ lệ $1/\sqrt{\bar k}$ | @eq:cha-root, @eq:cha-relative | $p$ nhỏ |
| $P(k) = \bar k^{\,k}\,\mathrm{e}^{-\bar k}/k!$ | @eq:cha-poisson | $p$ nhỏ và có nhiều chỗ |
| $\ln N! \approx N\ln N - N$ | @eq:cha-stirling | $N$ lớn: ở 100 thì sai 0,9 % |
| $P \propto \mathrm{e}^{-E/(k_\mathrm{B}T)}$ | @eq:cha-boltzmann | kho lớn; một cách sắp xếp có năng lượng $E$ |
| hình chuông | @eq:cha-bell | có nhiều bước, và không ở quá xa giữa |

Gần như mọi hàng đều là toán học. Chỉ hàng của carbon cần một tỉ lệ đo được, và chỉ định luật Boltzmann nói đến năng lượng. Hoá học trở lại với câu hỏi các chỗ có độc lập hay không. Các nguyên tử bromine trong một phân tử thì có, gần đúng ở mức tốt. Các phân tử trên một dải giấy chật chội thì không.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | số chỗ, số đồng xu hay số bước | @sec:count-the-ways |
| $k$ | bao nhiêu chỗ trong đó có tính chất đang xét | @sec:count-the-ways |
| $p$ | xác suất để một chỗ có tính chất ấy; ở nơi khác là áp suất | @sec:count-the-ways |
| $W$ | số cách | @sec:count-the-ways |
| $P$ | xác suất của một kết quả | @sec:count-the-ways |
| $\bar k$ | trung bình của số đếm | @sec:mean-and-spread |
| $\sigma$ | độ phân tán của số đếm, khi biết mọi xác suất | @sec:mean-and-spread |
| $x$ | trong một đám đông, thừa số khi thêm một gói | @sec:sharing-energy |
| $j$ | số gói ở một chỗ; với hình chuông là khoảng cách đến trung bình | @sec:sharing-energy |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao vạch giữa của $\ce{CBr4}$ cao nhất? Mỗi chỗ trong bốn chỗ góp vào điều gì? (@sec:count-the-ways)
2. Bạn đếm được 400 tế bào dưới kính hiển vi. Bạn biết con số ấy tốt đến đâu? Muốn độ không đảm bảo còn một nửa thì phải đếm bao nhiêu? (@sec:mean-and-spread)
3. Nhiều đồng xu hơn: cái gì lớn lên, và cái gì nhỏ đi? (@sec:big-numbers)
4. Vừa có mười mặt ngửa liên tiếp. Làm sao tỉ lệ quay về một nửa, nếu đồng xu không nợ bạn điều gì? (@sec:big-numbers)
5. Vì sao chỗ không có gói nào lại là chỗ hay gặp nhất, dù mọi chỗ đều như nhau? (@sec:sharing-energy)
6. Một dải giấy được làm dài gấp bốn. Hai vết cách nhau xa thêm bao nhiêu, và rộng thêm bao nhiêu? (@sec:many-small-steps)
