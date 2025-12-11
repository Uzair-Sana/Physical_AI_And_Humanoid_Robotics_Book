
using UnityEngine;
using Unity.Robotics.ROSTCPConnector;
using RosMessageTypes.Geometry;
using RosMessageTypes.Sensor;

public class RosUnityInterface : MonoBehaviour
{
    ROSConnection ros;
    public string unityCmdVelTopicName = "/unity_cmd_vel";
    public string unityCameraImageTopicName = "/unity_camer-image";
    public Camera virtualCamera;

    // Publishers
    private Publisher<ImageMsg> cameraImagePublisher;

    void Start()
    {
        ros = ROSConnection.Get = ROSConnection.instance;

        // Subscribers
        ros.Subscribe<TwistMsg>(unityCmdVelTopicName, ReceiveCmdVel);

        // Publishers
        cameraImagePublisher = ros.RegisterPublisher<ImageMsg>(unityCameraImageTopicName);

        Debug.Log("ROS Unity Interface initialized.");
    }

    void ReceiveCmdVel(TwistMsg twistMessage)
    {
        Debug.Log($"Received /unity_cmd_vel - Linear X: {twistMessage.linear.x}, Angular Z: {twistMessage.angular.z}");
        // Implement robot control logic here based on twistMessage
        // For example, apply forces or set velocities to a GameObject
    }

    void Update()
    {
        // Example: Publish camera image every frame or at a fixed rate
        PublishCameraImage();
    }

    void PublishCameraImage()
    {
        if (virtualCamera == null)
        {
            Debug.LogError("Virtual camera not assigned for image publishing.");
            return;
        }

        RenderTexture currentRT = RenderTexture.active;
        RenderTexture.active = virtualCamera.targetTexture;

        virtualCamera.Render();

        Texture2D image = new Texture2D(virtualCamera.targetTexture.width, virtualCamera.targetTexture.height);
        image.ReadPixels(new Rect(0, 0, virtualCamera.targetTexture.width, virtualCamera.targetTexture.height), 0, 0);
        image.Apply();

        RenderTexture.active = currentRT;

        byte[] imageData = image.EncodeToPNG(); // or EncodeToJPG
        Destroy(image); // Clean up the Texture2D

        ImageMsg imageMsg = new ImageMsg();
        imageMsg.header.stamp = ROSConnection.Get = ROSConnection.instance.TimeNow();
        imageMsg.header.frame_id = virtualCamera.name;
        imageMsg.height = (uint)virtualCamera.targetTexture.height;
        imageMsg.width = (uint)virtualCamera.targetTexture.width;
        imageMsg.encoding = "png"; // or "jpeg"
        imageMsg.is_bigendian = 0;
        imageMsg.step = (uint)(virtualCamera.targetTexture.width * 3); // Assuming 3 bytes per pixel (RGB)
        imageMsg.data = imageData;

        cameraImagePublisher.Publish(imageMsg);
        // Debug.Log("Published camera image.");
    }
}
