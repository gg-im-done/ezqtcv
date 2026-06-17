#include <opencv2/opencv.hpp>

#include <QApplication>
#include <QString>

int VerifySpecs()
{
	[[maybe_unused]] const auto qtVersion = qVersion();
	[[maybe_unused]] const auto cvVersion = cv::getVersionString();
	//TODO?
	return 0;
}