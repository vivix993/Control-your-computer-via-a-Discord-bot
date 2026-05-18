package com.rpa.orchestrator;
import org.jspecify.annotations.NonNull;
import org.springframework.web.bind.annotation.*;
import java.util.Map;
import java.util.Queue;
import java.util.HashMap;
@RestController
@RequestMapping("/api")
public class BotController {
    private final Queue<QueueTask> queueTask = new java.util.concurrent.ConcurrentLinkedQueue<>();
    @PostMapping("/getTask")
    public Map<String, String> posttelo(@RequestBody @NonNull RobotRequest request) {
        Map<String, String> response = new HashMap<>();
        String robotId = request.getRobotId();
//        проверка ID робота
        if ("robot_1".equals(robotId)) {
            response.put("answer", "");
            response.put("taskId", "");
        } else if ("robot_scrin".equals(robotId)) {
            QueueTask task = queueTask.poll();
            if (task == null) {
                response.put("answer", "null");
            } else {
                response.put("answer", task.getData());
            }
        } else {
            response.put("answer", "");
            response.put("taskId", "");
        }
        return response;
    }
    @GetMapping("/MessageDS")
    public Map<String, String> checkStatus(@RequestParam String robotId) {
        Map<String, String> response = new HashMap<>();
        //        проверка ID робота
        if ("robot_ds".equals(robotId)) {
            response.put("answer", "");
        } else  {
            response.put("answer", "я вас незнаю");
        }
        return response;
    }
    @GetMapping("/postTask")
    public Map<String, String> postTask(@RequestParam String robotId,@RequestParam String command) {
        Map<String, String> response = new HashMap<>();
        //        проверка ID робота
        if ("robot_ds".equals(robotId)) {
            response.put("answer", "сообщение было принято");
            queueTask.add(new QueueTask(command));
//            откладка
            System.out.println("команда:"+command);
            System.out.println("очередь"+ queueTask);
        } else {
            response.put("answer", "я вас незнаю");
        }
        return response;
    }
    static class RobotRequest {
        private String command;
        public String getCommand(){
            return command;
        }
        private String robotId;
        private String image;
        public String getRobotId() {
            return robotId;
        }
        public void setRobotId(String robotId) {
            this.robotId = robotId;
        }
    }
}