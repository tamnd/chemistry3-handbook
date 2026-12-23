---
title: Đếm và ngẫu nhiên
source: content/F1-mathematics-for-chemists/11-counting-and-chance/index.md
source_hash: 935e6917
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cha-bacterium {fig=f1-11-bacterium width=1}
Một vi khuẩn và một mililít nước, không cùng tỉ lệ. Một cái que 1,5 fL rộng 0,9 µm thì dài 2,7 µm. Trong tế bào, bạn có thể đếm các ion hydrogen tự do ngay trên trang giấy.
:::

Vi khuẩn *Escherichia coli* là một cái que có hai đầu tròn. Một tế bào đã ngừng lớn có thể tích chừng 1,5 fL [@volkmer2011, table 1]. Một femtôlít là $10^{-15}$ L. Trong một nghiên cứu, sau một cú sốc acid, phần lớn tế bào đưa pH bên trong trở lại một giá trị từ 7,0 đến 7,5 [@martinez2012]. Hãy lấy 7,5. Trong tế bào có bao nhiêu ion $\ce{H+}$ tự do?

Chỉ cần một dòng. Ở pH 7,5, một lít có $10^{-7{,}5}$ mol ion ấy, nên

$$ \qty{1.5}{}\times10^{-15}\ \mathrm{L} \times 10^{-\qty{7.5}{}}\ \mathrm{mol/L} \times \const[4]{N_A} = 29. $$

Hai mươi chín! "Tự do" nghĩa là lúc này không protein nào và không chất đệm nào giữ ion ấy. Tế bào đầy protein, và toàn bộ hoá học của nó diễn ra ở pH này. Nhưng những ion làm nên pH thì viết tay ra một danh sách cũng đủ chỗ.

Bây giờ hãy tưởng tượng một máy ảnh thấy được từng ion tự do. (Không ai có cái máy ấy.) Bạn chụp tế bào một tấm, một lát sau chụp tấm nữa, và cứ thế. Giữa hai tấm ảnh, vài ion bị một protein bắt lấy, và vài ion khác được thả ra. Bạn đếm được gì? Hãy chọn một câu trả lời trước khi đọc tiếp.

1. Luôn luôn 29. pH là 7,5, và điều đó định sẵn con số.
2. Thường là một số nằm giữa 20 và 40.
3. Bất cứ số nào, từ không đến vài trăm. Đó là ngẫu nhiên, và không ai nói thêm được gì.
4. Câu hỏi không có nghĩa. pH là tính chất của một dung dịch, chứ không phải số ion đếm được.

Với một cốc nước thì không ai hỏi như vậy. Một mililít ở pH 7 có $6\times10^{13}$ ion tự do, và máy đo pH chỉ cùng một giá trị suốt cả ngày. Nhưng các ion trong cốc cũng bị bắt và được thả ra một cách ngẫu nhiên, y như các ion trong tế bào. Đâu đó trên đường từ 29 đến $6\times10^{13}$, ngẫu nhiên biến thành một con số mà bạn tin được đến nhiều chữ số.

Đó là chủ đề của chương này. "Đó là ngẫu nhiên" thường nghe như lời kết thúc một cuộc trò chuyện, như trong câu trả lời thứ ba. Với nhà hoá học, đó là lời mở đầu. Một số đếm phó mặc cho ngẫu nhiên vẫn tuân theo các định luật, và số đếm càng lớn thì các định luật ấy càng cho bạn biết nhiều. Nhờ chúng mà nhiệt độ, áp suất và pH có giá trị rõ ràng.

Công cụ duy nhất bạn cần là phép đếm. Ta bắt đầu với các cách dựng nên một phân tử.

## Mục tiêu

Sau chương này bạn có thể:

- đếm xem một kết quả có thể đến theo bao nhiêu cách, bằng một cái cây và bằng một công thức;
- nói các vạch của một phổ khối lượng cao bao nhiêu khi biết tỉ lệ của các đồng vị;
- nói một số đếm lệch khỏi trung bình bao xa, với 29 ion và với một mol;
- cho thấy vì sao các phân tử của một vật ấm chia nhau năng lượng theo $\mathrm{e}^{-E/k_\mathrm{B}T}$;
- nói khi nào đường cong hình chuông đúng, và khi nào không.

## Bạn đã sẵn sàng chưa?

1. Bạn gieo xúc xắc hai lần. Xác suất để được hai mặt sáu là bao nhiêu?
2. Khoảng một nửa số nguyên tử bromine có số khối 79, số còn lại có số khối 81. Phân tử $\ce{Br2}$ có thể có những số khối nào?
3. Căn bậc hai của 10 000 là bao nhiêu, và của $10^{24}$?
4. Viết $\ln 2 + \ln 3 + \ln 4$ thành một logarit.
5. Trong 1 L có bao nhiêu ion, khi nồng độ của chúng là $10^{-7}$ mol/L?

Các câu trả lời là 1/36; 158, 160 và 162; 100 và $10^{12}$; $\ln 24$; $6{,}0\times10^{16}$. Nếu câu thứ hai còn mới với bạn, hãy xem @sec:atoms-of-one-element trước. Logarit nằm trong @sec:which-power.

## Dự đoán

Bạn tung 100 đồng xu và đếm số mặt ngửa. Bạn làm thế mười lần. Trong mười lần tung ấy, bao nhiêu lần bạn thấy *đúng* 50 mặt ngửa? Hãy viết ra một số từ 0 đến 10, và giữ tờ giấy lại. @sec:mean-and-spread sẽ quay lại với nó.
