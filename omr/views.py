from django.shortcuts import render
from .engine import detect_answers
from .grader import evaluate
import cv2

def upload(request):
    return render(request, 'upload.html')

def process(request):
    if request.method == 'POST':
        img = request.FILES['image']
        path = 'media/' + img.name

        with open(path, 'wb+') as f:
            for c in img.chunks():
                f.write(c)

        image = cv2.imread(path)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        thresh = cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)[1]

        answers = detect_answers(thresh)
        score, report = evaluate(answers)

        return render(request, 'result.html', {
            'score': score,
            'total': len(answers),
            'report': report
        })
